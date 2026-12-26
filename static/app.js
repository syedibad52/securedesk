'use strict';
const form = document.querySelector('#labform');
const run = document.querySelector('#run');
const result = document.querySelector('.results');
const title = document.querySelector('#resultTitle');
const message = document.querySelector('#resultText');
const checks = document.querySelector('#checks');
const sample = {username:'student_demo',password:'DemoOnly2026!',login_username:'student_demo',login_password:'DemoOnly2026!'};
const presets = {valid:{}, wrong:{login_password:'WrongDemo2026!'}, invalid:{login_username:'invalid name!'}, short:{password:'short'}};
function display(heading, text, items=[], state='') {
  result.className = 'panel results '+state;
  title.textContent=heading; message.textContent=text; checks.replaceChildren();
  for(const item of items){const li=document.createElement('li');li.textContent=item;checks.append(li);}
}
for(const button of document.querySelectorAll('[data-test]')){
  button.addEventListener('click',()=>{
    const values={...sample,...presets[button.dataset.test]};
    for(const [key,value] of Object.entries(values)) form.elements.namedItem(key).value=value;
    display('Preset loaded','Press Run security check to execute this test.');
  });
}
form.addEventListener('submit',async event=>{
  event.preventDefault();run.disabled=true;display('Running…','Executing server-side validation and database operations.');
  try {
    const response=await fetch('/api/check',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(Object.fromEntries(new FormData(form)))});
    const data=await response.json();
    if(!response.ok) display('Request rejected',data.error||'Unable to complete the request.',[],'fail');
    else display(data.authenticated?'Login accepted':'Login rejected',data.message,data.checks,data.authenticated?'ok':'fail');
  } catch { display('Connection error','Start the local server or use a deployed URL.',[],'fail'); }
  finally{run.disabled=false;}
});
