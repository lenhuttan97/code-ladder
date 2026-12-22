const response = new Response('{"a": 1}');
await response.text();
await response.json();
