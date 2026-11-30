#!/usr/bin/node
function add (a, b) {
  return a + b;
}

const numa = parseInt(process.argv[2]);
const numb = parseInt(process.argv[3]);

console.log(add(numa, numb));
