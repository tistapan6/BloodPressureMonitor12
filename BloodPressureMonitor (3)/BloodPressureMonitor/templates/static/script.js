async function saveVitals(){

let name=
document.getElementById(
"name"
).value;

let sys=
document.getElementById(
"sys"
).value;

let dia=
document.getElementById(
"dia"
).value;


await fetch(
"/api/vital-update",

{

method:"POST",

headers:{

"Content-Type":
"application/json"

},

body:JSON.stringify({

patient_name:name,
systolic_pressure:sys,
diastolic_pressure:dia

})

}

);


loadDashboard();

loadLogs();

}



async function loadDashboard(){

let response=
await fetch(
"/api/vitals"
);

let data=
await response.json();

let output="";


data.forEach(item=>{

let danger = "";
// This logic matches your assignment requirement 
if (item.systolic_pressure > 140 || item.diastolic_pressure > 90) {
    danger = "high";
}


output+=`

<tr class="${danger}">

<td>${item.patient_name}</td>

<td>${item.systolic_pressure}</td>

<td>${item.diastolic_pressure}</td>

</tr>

`;

});


document.getElementById(
"dashboard"
).innerHTML=output;

}



async function loadLogs(){

let response=
await fetch(
"/api/logs"
);

let data=
await response.json();

let output="";


data.forEach(item=>{

output+=`

<li>

${item.patient_name}

:

${item.systolic_pressure}

/

${item.diastolic_pressure}

</li>

`;

});


document.getElementById(
"logs"
).innerHTML=output;

}


loadDashboard();

loadLogs();