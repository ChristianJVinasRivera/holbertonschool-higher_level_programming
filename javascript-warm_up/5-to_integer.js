#!/usr/bin/node
const number = Number.parseInt(process.argv[2], 10);
console.log(Number.isNaN(number) ? 'Not a number' : `My number: ${number}`);
