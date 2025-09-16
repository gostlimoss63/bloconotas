fetch("/content")
  .then(r => r.text())
  .then(d => document.getElementById("content").innerHTML = d);

fetch("/sidebar")
  .then(r => r.text())
  .then(d => document.getElementById("sidebar").innerHTML = d);
