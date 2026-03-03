from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    # HARDCODED predictions to test
    predictions = {
        'Sunil KC (RSP)': 32450,
        'Kabir Sharma (NC)': 22850,
        'Maniram Phuyal (UML)': 18950,
        'Kunti Devi Pokharel (RPP)': 9796
    }
    
    total_votes = 84046
    
    return render_template(
        "index.html",
        predictions=predictions,
        total_votes=total_votes
    )

if __name__ == "__main__":
    app.run(debug=True, port=5000)