function combineFbsEditions(current, incoming) {
  if (!current) return incoming;
  const time = value => Number.isFinite(Date.parse(value)) ? Date.parse(value) : -Infinity;
  const source = edition => time(edition.verified);
  const forward = edition => time(edition.forward_verified || edition.verified);
  const study = edition => time(edition.validation_verified_utc || edition.verified);
  let history = incoming;
  if (source(incoming) < source(current) ||
      (source(incoming) === source(current) && study(incoming) < study(current)) ||
      (incoming.manifest === current.manifest && !incoming.active && current.active)) {
    history = current;
  }
  const quoted = forward(incoming) >= forward(current) ? incoming : current;
  const merged = {...history};
  for (const key of ["week", "start", "end", "forward_verified", "pregame_issued_utc"]) {
    if (key in quoted) merged[key] = quoted[key];
    else delete merged[key];
  }
  return merged;
}
