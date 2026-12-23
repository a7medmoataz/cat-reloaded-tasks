function shortestString(strings) {
  if (strings.length === 0) return null;

  let shortest = strings[0];
  strings.forEach((str) => {
    if (str.length < shortest.length) {
      shortest = str;
    }
  });
  return shortest;
}

const input = ["code", "backend", "ai", "circle"];

const result = shortestString(input);

if (result === null) {
  console.log("The list is empty.");
} else {
  console.log(
    `${result} is the shortest string with ${result.length} characters.`,
  );
}
