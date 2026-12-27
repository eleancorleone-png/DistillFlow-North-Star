import assert from "node:assert/strict";
import {createHash} from "node:crypto";
import {McpServer,createMcpHandler} from "../ns-mcp-events-sdk26-candidate/node_modules/@modelcontextprotocol/server/dist/index.mjs";
import {EventsExtension,InMemoryWebhookSubscriptionStore} from "../ns-mcp-events-sdk26-candidate/node_modules/@modelcontextprotocol/server/dist/ext/events/index.mjs";
import {verifyWebhookRequest} from "../ns-mcp-events-sdk26-candidate/node_modules/@modelcontextprotocol/client/dist/ext/events/index.mjs";
import {z} from "../ns-mcp-events-sdk26-candidate/node_modules/zod/index.js";
const endpoint="https://mcp.invalid/mcp", callback="https://callback.invalid/events";
const secret="whsec_"+Buffer.alloc(32,7).toString("base64");
const sha=x=>createHash("sha256").update(x).digest("hex");
const docCaps={events:{}}, extCaps={extensions:{"io.modelcontextprotocol/events":{}}};
let principal="dummy-owner", blocked=0, callbackAttempts=0, callbackUnexpected=0, sequence=0;
let callbacks=[], trace=[], errors=[];
globalThis.fetch=async()=>{blocked++;throw Error("external network disabled")};
const store=new InMemoryWebhookSubscriptionStore();
const events=new EventsExtension({
 webhookTtlMs:120000,webhookRetryDelaysMs:[],webhookStore:store,getPrincipal:()=>principal,
 webhookSender:async req=>{
   callbackAttempts++;assert.equal(req.url,callback);
   const request=new Request(callback,{method:"POST",headers:req.headers,body:req.body});
   const body=JSON.parse(req.body);const h=new Headers(req.headers);
   const v=await verifyWebhookRequest(request,{forSubscription:()=>undefined,pending:()=>[secret]});
   if(v.kind!=="verification"){callbackUnexpected++;throw Error("unexpected_non_challenge_callback");}
   const responseBody=await v.response.text();
   callbacks.push({request_type:body.type,challenge_nonempty:typeof body.challenge==="string"&&body.challenge.length>0,body_sha256:sha(req.body),header_names:["webhook-id","webhook-timestamp","webhook-signature","x-mcp-subscription-id"].map(k=>({name:k,present:h.has(k)})),sdk_verified_signature:v.kind==="verification",response_status:v.response.status,challenge_echo_exact:JSON.parse(responseBody).challenge===body.challenge});
   return {status:v.response.status,body:responseBody};
 },onerror:e=>errors.push(e.name)
});
events.registerEvent("job.completed",{description:"Fixed dummy event only",emitOnly:true,replay:false,delivery:{poll:false,push:false},inputSchema:z.object({job_id:z.literal("dummy-f10")}).strict(),payloadSchema:z.object({job_id:z.literal("dummy-f10")}).strict(),match:(_ctx,e,a)=>e.data.job_id===a.job_id});
const handler=createMcpHandler(()=>new McpServer({name:"north-star-openai-modern-wire-synthetic",version:"0.0.1"},{capabilities:{events:{}},extensions:[events]}),{responseMode:"json",legacy:"stateless",onerror:e=>errors.push(e.name)});
// This narrow adapter exists only in the finite single-owner .invalid fixture.
// It never changes principal validation or a generic not-found into success.
let knownActiveId=null, cancelledId=null, cancelledResult=null, idempotentReplies=0;
function fixedTuple(p,method){
 const args=p?.arguments, d=p?.delivery;
 return p?.name==="job.completed" && args && Object.keys(args).length===1 && args.job_id==="dummy-f10" &&
   d?.mode==="webhook" && d.url===callback &&
   (method==="events/subscribe" ? Object.keys(d).length===3 && d.secret===secret : Object.keys(d).length===2);
}
function knownRecord(rec,id){
 return rec?.id===id && rec.principal==="dummy-owner" && rec.name==="job.completed" &&
   rec.arguments?.job_id==="dummy-f10" && Object.keys(rec.arguments).length===1 && rec.url===callback;
}
async function fixtureFetch(req){
 const body=await req.clone().json(), method=body.method, args=body.params;
 const who=principal;
 const scoped=who==="dummy-owner" && (method==="events/subscribe"||method==="events/unsubscribe") &&
   fixedTuple(args,method);
 const before=knownActiveId ? await store.get(knownActiveId) : undefined;
 // Actual SDK validates and acts first, including wrong principal and bad parameters.
 const response=await handler.fetch(req);
 if(!scoped || who!==principal || response.status!==200)return response;
 const reply=await response.clone().json();
 if(reply.jsonrpc!=="2.0" || reply.id!==body.id)return response;
 if(method==="events/subscribe" && reply.result && !reply.error && typeof reply.result.id==="string"){
   const active=await store.get(reply.result.id);
   if(knownRecord(active,reply.result.id)){knownActiveId=reply.result.id;cancelledId=null;cancelledResult=null;}
   return response;
 }
 if(method==="events/unsubscribe" && reply.result && !reply.error &&
      knownActiveId && knownRecord(before,knownActiveId) && !(await store.get(knownActiveId))){
   cancelledId=knownActiveId;cancelledResult=structuredClone(reply.result);knownActiveId=null;
   return response;
 }
 if(method==="events/unsubscribe" && reply.error?.code===-32023 && reply.error?.data?.kind==="subscription" &&
       cancelledId && cancelledResult!==null && knownActiveId===null && !(await store.get(cancelledId))){
   idempotentReplies++;
   return new Response(JSON.stringify({jsonrpc:"2.0",id:body.id,result:structuredClone(cancelledResult)}),{status:200,headers:{"content-type":"application/json"}});
 }
 return response;
}
const scrub=x=>JSON.parse(JSON.stringify(x).replaceAll(secret,"<fixed-dummy-secret-redacted>"));
async function rpc(label,method,params,caps){
  const body={jsonrpc:"2.0",id:++sequence,method,params:{...params,_meta:{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{name:"synthetic-openai-shape-probe",version:"0.0.1"},"io.modelcontextprotocol/clientCapabilities":caps}}};
  const headers={"content-type":"application/json",accept:"application/json, text/event-stream","mcp-protocol-version":"2026-07-28","mcp-method":method};
  if(params.name)headers["mcp-name"]=params.name;
  let response=await fixtureFetch(new Request(endpoint,{method:"POST",headers,body:JSON.stringify(body)}));
  const raw=await response.text();let parsed;try{parsed=JSON.parse(raw);}catch{parsed={non_json:true,body_sha256:sha(raw)};}
  trace.push({label,principal:principal??"synthetic-unauthorized",request:scrub(body),headers,status:response.status,response:scrub(parsed),raw_response_sha256:sha(raw)});
  return parsed;
}
const subscribe={name:"job.completed",arguments:{job_id:"dummy-f10"},delivery:{mode:"webhook",url:callback,secret},cursor:null,ttlMs:60000};
const stop={name:"job.completed",arguments:{job_id:"dummy-f10"},delivery:{mode:"webhook",url:callback}};
const good=x=>x&&x.result&&!x.error;
async function count(){let n=0;for await(const r of store.listByName("job.completed"))n++;return n;}
function details(r){return r?{principal_matches:r.principal===principal,args_match:r.arguments?.job_id==="dummy-f10",finite_expiry:Number.isFinite(r.expiresAt),expiresAt:r.expiresAt}:null;}
let summary={};
try{
 const docList=await rpc("list_doc_capability","events/list",{},docCaps);
 const extList=await rpc("list_extension_capability","events/list",{},extCaps);
 summary.docs_capability_list_ok=Boolean(good(docList));summary.extension_list_ok=Boolean(good(extList));summary.list_names=extList.result?.events?.map(x=>x.name)??[];
 principal=null;const u=await rpc("subscribe_unauthorized","events/subscribe",subscribe,extCaps);
 summary.unauthorized_denied=Boolean(u.error);summary.no_subscription_after_unauthorized=(await count())===0;summary.no_callback_after_unauthorized=callbackAttempts===0;
 principal="dummy-owner";const wrong=await rpc("subscribe_wrong_filter","events/subscribe",{...subscribe,arguments:{job_id:"wrong-dummy"}},extCaps);
 summary.wrong_filter_denied=Boolean(wrong.error);summary.no_subscription_after_wrong_filter=(await count())===0;summary.no_callback_after_wrong_filter=callbackAttempts===0;
 let before=Date.now();const docSub=await rpc("subscribe_doc_capability","events/subscribe",subscribe,docCaps);summary.docs_capability_subscribe_ok=Boolean(good(docSub));
 let active=docSub, caps=docCaps;
 if(!good(docSub)){before=Date.now();active=await rpc("subscribe_extension_capability","events/subscribe",subscribe,extCaps);caps=extCaps;}
 summary.valid_subscribe_ok=Boolean(good(active));summary.first_active=active.result??null;
 if(good(active)&&typeof active.result.id==="string"){
   const id=active.result.id;const first=await store.get(id);summary.active_record=details(first);summary.first_count=await count();
   summary.cursor_null=active.result.cursor===null;summary.truncated_false=active.result.truncated===false;summary.first_finite_ttl_in_range=Number.isFinite(first?.expiresAt)&&first.expiresAt>before&&first.expiresAt<=Date.now()+60000;
   const r=await rpc("refresh_same_identity","events/subscribe",{...subscribe,ttlMs:90000},caps);
   const after=await store.get(id);summary.refresh_ok=Boolean(good(r));summary.refresh_same_id=r.result?.id===id;summary.refreshed_count=await count();summary.refresh_extends=after?.expiresAt>first?.expiresAt;summary.refresh_finite_ttl_in_range=Number.isFinite(after?.expiresAt)&&after.expiresAt<=Date.now()+90000;
   principal="other-dummy";const other=await rpc("unsubscribe_other_principal","events/unsubscribe",stop,caps);summary.other_principal_unsubscribe_denied=Boolean(other.error);summary.owner_subscription_retained=Boolean(await store.get(id));
   principal="dummy-owner";const ended=await rpc("unsubscribe_owner","events/unsubscribe",stop,caps);summary.owner_unsubscribe_ok=Boolean(good(ended));summary.removed=!(await store.get(id));summary.final_count=await count();
   const repeat=await rpc("unsubscribe_repeat","events/unsubscribe",stop,caps);summary.repeat_unsubscribe_ok=Boolean(good(repeat));summary.repeat_unsubscribe_error=repeat.error?.code??null;
   // Wrong/unknown identity and changed filter/URL must still receive SDK refusal.
   principal="other-dummy"; const wrongAfter=await rpc("other_principal_after_cancel","events/unsubscribe",stop,caps);
   summary.other_after_cancel_denied=Boolean(wrongAfter.error);
   principal=null; const missingAfter=await rpc("missing_principal_after_cancel","events/unsubscribe",stop,caps);
   summary.missing_after_cancel_denied=Boolean(missingAfter.error);
   principal="dummy-owner";const wrongArgs=await rpc("changed_filter_after_cancel","events/unsubscribe",{...stop,arguments:{job_id:"wrong-dummy"}},caps);
   summary.changed_filter_denied=Boolean(wrongArgs.error);
   const wrongUrl=await rpc("changed_url_after_cancel","events/unsubscribe",{...stop,delivery:{mode:"webhook",url:"https://different.invalid/events"}},caps);
   summary.changed_url_denied=Boolean(wrongUrl.error);
   const again=await rpc("resubscribe_same_fixed_tuple","events/subscribe",subscribe,caps);
   summary.resubscribe_active=Boolean(good(again)&&await store.get(again.result.id));
   const endAgain=await rpc("unsubscribe_new_active","events/unsubscribe",stop,caps);
   summary.new_active_removed_by_sdk=Boolean(good(endAgain)&&!(await store.get(again.result.id)));
   const repeatAgain=await rpc("unsubscribe_new_active_repeat","events/unsubscribe",stop,caps);
   summary.new_generation_repeat_ok=Boolean(good(repeatAgain));
   summary.final_count=await count();
   summary.idempotent_fixture_replies=idempotentReplies;
 }
 summary.all_challenges_signature_and_echo=callbacks.length>0&&callbacks.every(x=>x.request_type==="verification"&&x.challenge_nonempty&&x.sdk_verified_signature&&x.response_status===200&&x.challenge_echo_exact&&x.header_names.every(y=>y.present));
}catch(e){summary.exception=e.name+":"+e.message;}
finally{await handler.close();}
console.log(JSON.stringify({status:"LOCAL_SYNTHETIC_MODERN_WIRE_OBSERVATIONS",summary,trace,callbacks,blocked_network_attempts:blocked,callback_attempts:callbackAttempts,unexpected_callback_attempts:callbackUnexpected,reported_sdk_errors:errors,persisted_subscription_state:false,chatgpt_tested:false},null,2));
