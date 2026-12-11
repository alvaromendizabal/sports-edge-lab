/* Insert at initialization. Keep deliberate, valid shared links across editions. */
function janusDivision(hostname, fragment) {
  const selected = new URLSearchParams(fragment.replace(/^#/, "")).get("division");
  if (selected === "ncaam" || selected === "ncaaw") return selected;
  return hostname.toLowerCase() === "ncaaw.janusforecast.com" ? "ncaaw" : "ncaam";
}
