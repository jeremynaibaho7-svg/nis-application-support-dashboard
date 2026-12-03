const ROOT='/dashboard-api'
async function request(path){
 const started=performance.now()
 try{const r=await fetch(`${ROOT}${path}`,{headers:{Accept:'application/json'}});const latency=Math.round(performance.now()-started);const data=await r.json().catch(()=>({}));if(!r.ok)throw new Error(data.error||`HTTP ${r.status}`);return{data,latency,ok:true}}
 catch(error){return{data:null,latency:Math.round(performance.now()-started),ok:false,error:error.message}}
}
export const getOverview=()=>request('/overview')
export const getHealth=()=>request('/health')
export const getDatabase=()=>request('/database')
export const getApiChecks=()=>request('/api-checks')
export const getLogs=()=>request('/logs')