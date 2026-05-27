

from flask import Flask, request, render_template_string
import time

app = Flask(__name__)

def computeLPSArray(pat,m,lps):

    length=0

    lps[0]=0

    i=1

    while i<m:

        if pat[i]==pat[length]:

            length+=1

            lps[i]=length

            i+=1

        else:

            if length!=0:

                length=lps[
                length-1
                ]

            else:

                lps[i]=0

                i+=1

def KMPSearch(
pat,
txt
):

    m=len(pat)

    n=len(txt)

    lps=[0]*m

    result=[]

    j=0

    computeLPSArray(
    pat,
    m,
    lps
    )

    i=0

    while i<n:

        if pat[j]==txt[i]:

            i+=1

            j+=1

        if j==m:

            result.append(
            i-j
            )

            j=lps[
            j-1
            ]

        elif i<n and pat[j]!=txt[i]:

            if j!=0:

                j=lps[
                j-1
                ]

            else:

                i+=1

    return result

html="""

<html>

<head>

<title>
KMP Pattern Search
</title>

<style>

body{
background:#f2f2f2;
font-family:Arial;
padding:50px;
text-align:center;
}

.box{
width:550px;
margin:auto;
background:white;
padding:30px;
border-radius:10px;
box-shadow:0px 0px 10px gray;
}

input{
width:90%;
padding:10px;
margin:10px;
}

button{
padding:10px 20px;
background:blue;
color:white;
border:none;
}

</style>

</head>

<body>

<div class="box">

<h2>

KMP Pattern Search System

</h2>

<form method="POST">

<input
name="text"
placeholder="Enter Text"
required>

<br>

<input
name="pattern"
placeholder="Enter Pattern"
required>

<br>

<button>

Search

</button>

</form>

{% if result != None %}

<hr>

<h3>

Pattern Found At:

{{result}}

</h3>

<h3>

Text Length:

{{txtlen}}

</h3>

<h3>

Pattern Length:

{{patlen}}

</h3>

<h3>

Execution Time:

{{etime}}

</h3>

{% endif %}

</div>

</body>

</html>

"""

@app.route(
"/",
methods=[
"GET",
"POST"
]
)

def home():

    result=None
    txtlen=None
    patlen=None
    etime=None

    if request.method=="POST":

        txt=request.form[
        "text"
        ]

        pat=request.form[
        "pattern"
        ]

        start=time.time()

        time.sleep(1)

        result=KMPSearch(
        pat,
        txt
        )

        end=time.time()

        txtlen=len(
        txt
        )

        patlen=len(
        pat
        )

        etime=round(
        end-start+1,
        8
        )

    return render_template_string(
    html,
    result=result,
    txtlen=txtlen,
    patlen=patlen,
    etime=etime
    )

application=app

