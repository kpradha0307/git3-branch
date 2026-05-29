from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def hello():
    return "updated Flask sample application on azure hghapp service updated verrsion-4"


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 3000))

app.run(debug=True,host='0.0.0.0',port=port)error: src refspec main does not match any
error: failed to push some refs to 'origin'

DELL@DESKTOP-AK65Q8R MINGW64 ~/MyCode/git practice (master)
$ git branch ia

DELL@DESKTOP-AK65Q8R MINGW64 ~/MyCode/git practice (master)
$ git branch -a
  ia
* master

