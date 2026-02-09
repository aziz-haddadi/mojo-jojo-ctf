from flask import Flask, request, Response
import datetime

app = Flask(__name__)

SECRET_TOKEN   = "K9pL2vR8xT4qM7wZ3nJ6cB0yF5hD1gA"
SECRET_MESSAGE = "h3re_1s_Y0ur_S3cret_mess4ge"

@app.route('/beacon', methods=['POST'])
def beacon():
    token = request.headers.get('X-Auth-Token', '').strip()
    ip    = request.remote_addr
    now   = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    if token != SECRET_TOKEN:
        print(f"[{now}] INVALID TOKEN {token} from {ip}")
        return Response("Invalid token\n", status=403)

    print(f"[{now}] VALID check-in from {ip} | token OK")
    return Response(SECRET_MESSAGE + "\n", status=200, mimetype="text/plain")

if __name__ == '__main__':
    print(f"Secret message that will be returned: {SECRET_MESSAGE}")
    app.run(host='0.0.0.0', port=80, debug=False)
