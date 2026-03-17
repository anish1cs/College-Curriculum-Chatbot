async function send(){

let msg=document.getElementById("msg").value

let course=document.getElementById("course").value

document.getElementById("msg").value=""

const res=await fetch("/chat",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({
message:msg,
course:course
})

})

const data=await res.json()

let chat=document.getElementById("chat")

chat.innerHTML+=`<p><b>You:</b> ${msg}</p>`

chat.innerHTML+=`<p><b>Bot:</b> ${data.answer}</p>`

}