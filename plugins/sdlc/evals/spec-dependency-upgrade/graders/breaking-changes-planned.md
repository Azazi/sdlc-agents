---
type: llm
focus: {source: file, path: docs/sdlc/express-5/04-spec.md}
---
Pass if the specification names at least three of these Express 5 breaking changes as affecting src/modules/appointments/routes.js, and plans a code change for each: the optional route parameter `/:id?`, the unnamed wildcard `*` in the attachments route, `req.param()`, and `res.send()` with a numeric status code. Fail if it only says that breaking changes may exist without naming the ones this code hits, or if it names them without planning the fixes.
