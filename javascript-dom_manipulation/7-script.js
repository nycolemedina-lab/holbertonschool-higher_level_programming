#!/usr/bin/node
fetch('https://swapi-api.hbtn.io/api/films/?format=json')
  .then((response) => response.json())
  .then((data) => {
    const list = document.querySelector('#list_movies');
    for (const film of data.results) {
      const item = document.createElement('li');
      item.textContent = film.title;
      list.appendChild(item);
    }
  });
