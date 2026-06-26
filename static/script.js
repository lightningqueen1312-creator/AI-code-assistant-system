async function askAI(){

let prompt=document.getElementById("prompt").value;

let response=await fetch("/ask",{

method:"POST",

headers:{

"Content-Type":"application/json"

},

body:JSON.stringify({

prompt:prompt

})

});

let data=await response.json();

document.getElementById("output").innerHTML=data.response;

}