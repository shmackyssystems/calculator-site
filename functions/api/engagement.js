const events = new Set(['visit', 'estimate', 'copy', 'self_test']);
const reply = status => new Response(null, {status, headers:{'Cache-Control':'no-store','X-Content-Type-Options':'nosniff'}});
export async function onRequestPost({request, env}) {
  if (new URL(request.url).hostname !== 'yardandbuildcalc.com' || request.headers.get('origin') !== 'https://yardandbuildcalc.com') return reply(403);
  if (!request.headers.get('content-type')?.startsWith('application/json')) return reply(415);
  const reader = request.body?.getReader();
  if (!reader) return reply(400);
  let bytes=0, raw=''; const decoder=new TextDecoder();
  for (;;) {
    const {value,done}=await reader.read(); if(done)break;
    bytes+=value.byteLength; if(bytes>100){await reader.cancel();return reply(413);}
    raw+=decoder.decode(value,{stream:true});
  }
  let data;try{data=JSON.parse(raw+decoder.decode());}catch{return reply(400);}
  if (!data || !events.has(data.event) || Object.keys(data).length!==1) return reply(400);
  if (!env.CALC_ENGAGEMENT) return reply(503);
  env.CALC_ENGAGEMENT.writeDataPoint({indexes:['concrete_calculator'],blobs:[data.event],doubles:[1]});
  return reply(204);
}
