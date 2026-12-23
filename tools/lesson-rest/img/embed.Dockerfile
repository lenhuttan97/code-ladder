# Only for recording embedding fixtures (llm/core 022+). Lessons themselves run offline.
FROM ladder-llm:cpu
USER root
RUN pip install --no-cache-dir sentence-transformers==6.3.0
