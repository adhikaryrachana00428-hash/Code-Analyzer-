async function analyze() {
  const code = document.getElementById("code").value;

  const res = await fetch("/analyze", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ code })
  });

  const data = await res.json();

  // Complexity badge color
  let c = data.complexity.complexity;
  let badgeClass = "green";

  if (c.includes("n²") || c.includes("n^2")) badgeClass = "yellow";
  if (c.includes("2^n")) badgeClass = "red";

  document.getElementById("complexity").innerHTML = `
    <h3>⚡ Complexity</h3>
    <div class="badge ${badgeClass}">${c}</div>
    <p>${data.complexity.reason}</p>
  `;

  document.getElementById("insights").innerHTML = `
    <h3> Insights </h3>
    <ul>${data.insights.map(i => `<li>${i}</li>`).join("")}</ul>
  `;

  document.getElementById("suggestions").innerHTML = `
    <h3> Suggestions </h3>
    <ul>${data.suggestions.map(s => `<li>${s}</li>`).join("")}</ul>
  `;
}