FROM ladder-pyweb
RUN pip install --no-cache-dir --root-user-action=ignore "fastapi[standard]==0.168.4"
