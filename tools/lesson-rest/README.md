# Lesson tools 

Run from the repo root. `T=tools/lesson-rest`

1. Write code in `tracks/<group>/<track>/L<n>-<level>/<nnn>-<slug>/code/` with a `run.sh` that prints PASS last.
   Start from `$T/templates/`, or from the run.sh of an accepted lesson. A line `# image: <name>` in run.sh makes
   check.sh and snap.sh run the lesson inside that Docker image (code is copied to /tmp/w, user is not root, HOME=/tmp).
   Without that line it runs on the host, and run.sh may start its own throwaway containers.
2. `$T/snap.sh <code dir> <file>...` records real output in `code/expected/<name>.txt`. Read it: is it what you expected?
3. Write `$T/src/<group>-<track>-<nnn>.md`: first line `title: ...`, optional lines `+ <url>  # note` (extra sources),
   one blank line, the lesson body starting at `# Mục tiêu`, a line `=====QUIZ`, then the quiz.
   Front matter (prereqs, sources, level) is generated from the roadmap.
   Directives, each alone on a line:
   - `@@code <file>` inserts a file from code/ as a fenced block
   - `@@func <file.py> name1,name2` inserts only those Python functions or classes
   - `@@out <file>` inserts expected/<name>.txt
   Full example: `tools/lesson-l2/src/python-fastapi-010.md`.
4. `python3 $T/mk.py <group/track> <nnn>...` builds lesson.md and quiz.md. Any indented line it prints is a problem to fix.
   "PREREQ NOT WRITTEN" is fine when another worker owns that lesson.
5. `$T/check.sh <group/track> <nnn>...` must print PASS; `$T/lint.sh <group/track> <nnn>...` must print only its summary line.

To change a lesson later, edit the src file and rebuild; never edit lesson.md directly.

Images present: ladder-llmapi (anthropic, pydantic, httpx, pytest, mcp, numpy, psycopg), ladder-pyweb (FastAPI, Django, SQLAlchemy, pytest), ladder-pycore (mypy, ruff, pytest), ladder-llm:cpu
(PyTorch CPU, numpy), postgres:18, postgres:19, mysql:8.4, redis:8, rabbitmq:4-management, apache/kafka, maven:3-eclipse-temurin-21,
node:22, node:24, node:26, nginx:alpine. New images: write `$T/img/<name>.Dockerfile`, pin versions, build as `ladder-<name>`,
and add a line here.
ladder-embed (img/embed.Dockerfile): ladder-llm:cpu + sentence-transformers 6.3.0, for recording embedding fixtures.
ladder-spring (img/spring.Dockerfile): maven:3-eclipse-temurin-21 + spring-context 7.1.1 jars in /opt/spring/lib. Folder-per-example run.sh: templates/run_spring.sh (RECORD=1 writes expected/).
ladder-springboot (img/springboot.Dockerfile): Spring Boot 4.2.1 starter-webmvc jars in /opt/boot/lib; templates/run_springboot.sh, boot_pom.xml.
ladder-express (img/express.Dockerfile): node:24 + express 5.3.0 in /node_modules; templates/run_express.sh.
ladder-llmprod (img/llmprod.Dockerfile): ladder-llmapi + fastapi 0.168.4, uvicorn 0.58.0.
ladder-fastapi (img/fastapi.Dockerfile): ladder-pyweb + fastapi[standard] 0.168.4, for the `fastapi` command.
