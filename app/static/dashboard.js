let chart;
const $ = id => document.getElementById(id);
const fmt = (v,d=1) => v===null||v===undefined ? "—" : Number(v).toFixed(d);
function metric(id,v,d=1){$(id).textContent=fmt(v,d)}
async function refresh(){
 try{
  const [lr,hr]=await Promise.all([fetch("/api/readings/latest"),fetch("/api/readings?limit=30")]);
  if(!lr.ok||!hr.ok)throw new Error("API error");
  const latest=await lr.json(),history=await hr.json();
  if(latest){
   metric("soilTemp",latest.soil_temperature_c);metric("moisture",latest.soil_moisture_pct);
   metric("ph",latest.soil_ph,2);metric("ec",latest.soil_ec_ms_cm,2);
   metric("airTemp",latest.air_temperature_c);metric("airHumidity",latest.air_humidity_pct);
   $("statusText").textContent="Receiving data";$("dot").style.background="#2bb889";
  }else{$("statusText").textContent="No sensor data yet";$("dot").style.background="#e5aa43"}
  const data=history.slice().reverse(),labels=data.map(x=>new Date(x.created_at).toLocaleTimeString());
  if(chart)chart.destroy();
  chart=new Chart($("chart"),{type:"line",data:{labels,datasets:[
   {label:"Soil moisture (%)",data:data.map(x=>x.soil_moisture_pct),borderColor:"#087f62",spanGaps:true,yAxisID:"y"},
   {label:"Soil temperature (°C)",data:data.map(x=>x.soil_temperature_c),borderColor:"#e58b35",spanGaps:true,yAxisID:"y1"}]},
   options:{responsive:true,interaction:{mode:"index",intersect:false},scales:{y:{beginAtZero:true,title:{display:true,text:"Moisture %"}},y1:{position:"right",grid:{drawOnChartArea:false},title:{display:true,text:"Temperature °C"}}}}});
  $("rows").innerHTML=history.length?history.map(x=>`<tr><td>${new Date(x.created_at).toLocaleString()}</td><td>${fmt(x.soil_temperature_c)}</td><td>${fmt(x.soil_moisture_pct)}</td><td>${fmt(x.soil_ph,2)}</td><td>${fmt(x.soil_ec_ms_cm,2)}</td><td>${fmt(x.air_temperature_c)}</td><td>${fmt(x.air_humidity_pct)}</td></tr>`).join(""):'<tr><td colspan="7">No readings received yet.</td></tr>';
 }catch(e){$("statusText").textContent="Server unavailable";$("dot").style.background="#dc5555"}
}
$("refreshBtn").addEventListener("click",refresh);refresh();setInterval(refresh,10000);
