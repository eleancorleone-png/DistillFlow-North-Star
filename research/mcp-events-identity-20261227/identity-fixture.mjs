import assert from "node:assert/strict";
import {createHmac,createHash} from "node:crypto";
import http from "node:http"; import https from "node:https"; import dns from "node:dns";
import {McpServer,createMcpHandler} from "../ns-events-idempotence-20261227/ns-mcp-events-sdk26-candidate/node_modules/@modelcontextprotocol/server/dist/index.mjs";
import {EventsExtension,InMemoryWebhookSubscriptionStore} from "../ns-events-idempotence-20261227/ns-mcp-events-sdk26-candidate/node_modules/@modelcontextprotocol/server/dist/ext/events/index.mjs";
import {verifyWebhookRequest} from "../ns-events-idempotence-20261227/ns-mcp-events-sdk26-candidate/node_modules/@modelcontextprotocol/client/dist/ext/events/index.mjs";
import {z} from "../ns-events-idempotence-20261227/ns-mcp-events-sdk26-candidate/node_modules/zod/index.js";
// Fixed synthetic-only adapter; no arbitrary URL, principal, event or signing key.
const endpoint="https://mcp.invalid/mcp",callback="https://callback.invalid/events";
const key=Buffer.alloc(32,7),secret="whsec_"+key.toString("base64");
const owner="dummy-owner",name="job.completed",job="dummy-f10",eventId="fixture-event-one";
const store=new InMemoryWebhookSubscriptionStore();
let principal=owner,sequence=0,network=0,challenges=0,delivered=0,observations={};
const blocked=()=>{network++;throw Error("network_disabled")};
http.request=blocked;https.request=blocked;dns.Resolver=class{constructor(){blocked()}};
dns.promises.Resolver=class{constructor(){blocked()}};globalThis.fetch=blocked;
const sha=x=>createHash("sha256").update(x).digest("hex");
const asRequest=(req,headers=req.headers)=>new Request(callback,{method:"POST",headers,body:req.body});
const events=new EventsExtension({
 webhookTtlMs:120000,webhookRetryDelaysMs:[],webhookStore:store,getPrincipal:()=>principal,
 webhookSender:async req=>{
  assert.equal(req.url,callback);assert.equal(req.trusted,false);
  const body=JSON.parse(req.body),headers=new Headers(req.headers);
  const subId=headers.get("x-mcp-subscription-id");
  if(body.type==="verification"){
    const verified=await verifyWebhookRequest(asRequest(req),{forSubscription:()=>undefined,pending:()=>[secret]});
    assert.equal(verified.kind,"verification");const responseBody=await verified.response.text();
    assert.equal(JSON.parse(responseBody).challenge,body.challenge);challenges++;
    return {status:verified.response.status,body:responseBody};
  }
  // Exact allowlisted fixture and active SDK record, before any test-only correction.
  assert.equal(body.eventId,eventId);assert.equal(body.name,name);assert.deepEqual(body.data,{job_id:job});
  const r=await store.get(subId);
  assert.equal(r?.principal,owner);assert.equal(r?.secret,secret);assert.equal(r?.url,callback);
  assert.equal(r?.name,name);assert.deepEqual(r?.arguments,{job_id:job});assert.ok(r.expiresAt>Date.now());
  const lookup={forSubscription:id=>id===subId?[secret]:undefined,pending:()=>[]};
  const original=await verifyWebhookRequest(asRequest(req),lookup);assert.equal(original.kind,"event");
  const oldHeader=headers.get("webhook-id");assert.notEqual(oldHeader,body.eventId);
  const changed=new Headers(headers);changed.set("webhook-id",body.eventId);
  const stale=await verifyWebhookRequest(asRequest(req,changed),lookup);
  assert.notEqual(stale.kind,"event");
  // Public sender adapter only in this fixed dummy fixture: same body, timestamp,
  // subscription ID; re-sign corrected standard-webhook ID as documented.
  const t=headers.get("webhook-timestamp");
  changed.set("webhook-signature","v1,"+createHmac("sha256",key).update(body.eventId+"."+t+".").update(req.body).digest("base64"));
  const corrected=await verifyWebhookRequest(asRequest(req,changed),lookup);
  assert.equal(corrected.kind,"event");assert.equal(changed.get("webhook-id"),body.eventId);
  assert.equal(changed.get("x-mcp-subscription-id"),subId);assert.equal(changed.get("webhook-timestamp"),t);
  observations={old_sdk_signature_valid:true,old_sdk_event_id_mismatch:true,header_without_resign_rejected:true,corrected_signature_valid:true,corrected_id_matches:true,same_body_sha256:sha(req.body),same_subscription_and_timestamp:true};
  delivered++;return {status:200,body:"{}"};
 }
});
const jobEvent=events.registerEvent(name,{description:"Fixed dummy event",emitOnly:true,replay:false,delivery:{poll:false,push:false},inputSchema:z.object({job_id:z.literal(job)}).strict(),payloadSchema:z.object({job_id:z.string()}).strict(),match:(_ctx,e,a)=>e.data.job_id===a.job_id});
const handler=createMcpHandler(()=>new McpServer({name:"north-star-fixed-identity-fixture",version:"0.0.1"},{capabilities:{events:{}},extensions:[events]}),{responseMode:"json",legacy:"stateless"});
async function rpc(method,params){
 const body={jsonrpc:"2.0",id:++sequence,method,params:{...params,_meta:{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{name:"fixture",version:"0.0.1"},"io.modelcontextprotocol/clientCapabilities":{events:{}}}}};
 const headers={"content-type":"application/json",accept:"application/json, text/event-stream","mcp-protocol-version":"2026-07-28","mcp-method":method};
 if(params.name)headers["mcp-name"]=params.name;
 return (await handler.fetch(new Request(endpoint,{method:"POST",headers,body:JSON.stringify(body)}))).json();
}
const subParams={name,arguments:{job_id:job},delivery:{mode:"webhook",url:callback,secret},cursor:null,ttlMs:60000};
try{
 const sub=await rpc("events/subscribe",subParams);assert.ok(sub.result?.id);assert.equal(challenges,1);
 await jobEvent.emit({eventId:"nonmatching-event",data:{job_id:"other-dummy"}});await events.settled();assert.equal(delivered,0);
 await jobEvent.emit({eventId,data:{job_id:job}});await events.settled();assert.equal(delivered,1);
 const stop=await rpc("events/unsubscribe",{name,arguments:{job_id:job},delivery:{mode:"webhook",url:callback}});assert.ok(stop.result);assert.equal(await store.get(sub.result.id),undefined);
 await jobEvent.emit({eventId:"post-cancel-event",data:{job_id:job}});await events.settled();assert.equal(delivered,1);assert.equal(network,0);
 console.log(JSON.stringify({status:"PASS_SCOPED_SYNTHETIC_SDK_EVENT_ID_ADAPTER",observations,challenges,delivered,nonmatch_zero:true,cancelled_zero:true,network_attempts:network,protected_store:"NOT_BOUND",native_callback:"NOT_RUN",native_wake:"NOT_RUN"},null,2));
}finally{await handler.close();}
