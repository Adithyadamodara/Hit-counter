import redis
import os
from flask import Flask 

app = Flask(__name__)

r = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=int(os.getenv("REDIS_PORT", 6379)),
    decode_responses=True
)

@app.route("/")
def index():
    count = r.incr("hits")
    return f"<h2> This page has been visited {count} time(s).</h2>"

@app.route("/reset")
def reset():
    r.set("hits",0)
    return "<h2>Counter reset.</h2>"

if __name__=="__main__":
    app.run(host="0.0.0.0", port=5000)