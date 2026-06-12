from flask import Flask, render_template, render_template_string, request, redirect, url_for
import socket

app = Flask(__name__, template_folder='.')

# System Memory Bank - Holds your live rates instantly
live_rates = {
    "USD_BUY": "174.0000", "USD_SELL": "177.4800", 
    "EUR_BUY": "197.0000", "EUR_SELL": "200.9400",
    "GBP_BUY": "228.0000", "GBP_SELL": "232.5600", 
    "AED_BUY": "46.5000", "AED_SELL": "47.4300",
    "SAR_BUY": "45.0000", "SAR_SELL": "45.9000", 
    "CHF_BUY": "215.0000", "CHF_SELL": "219.3000",
    "CNY_BUY": "24.5000", "CNY_SELL": "24.9900", 
    "CAD_BUY": "119.0000", "CAD_SELL": "121.3800"
}

@app.route('/')
def index():
    # Displays the main advertising board to the Smart TV
    return render_template('index.html', rates=live_rates)

@app.route('/admin', methods=['GET', 'POST'])
def admin():
    # Secret update counter page for you or your counter staff
    if request.method == 'POST':
        for key in live_rates.keys():
            if key in request.form:
                live_rates[key] = request.form[key]
        return redirect(url_for('index'))
        
    # Simple form wrapper layout for typing rates easily
    admin_form = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Ammann Counter Control</title>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <style>
            body { background: #0f172a; color: #fff; font-family: sans-serif; padding: 20px; }
            h1 { color: #c5a059; text-align: center; }
            form { max-width: 500px; margin: 0 auto; background: #1e293b; padding: 20px; border-radius: 8px; border: 1px solid #c5a059; }
            .row { display: flex; justify-content: space-between; margin-bottom: 12px; align-items: center; }
            label { font-weight: bold; color: #cbd5e1; }
            input { background: #334155; border: 1px solid #cbd5e1; color: #fff; padding: 8px; text-align: center; font-size: 1.1rem; border-radius: 4px; width: 120px; }
            button { width: 100%; background: #c5a059; color: #0f172a; font-size: 1.2rem; font-weight: bold; padding: 12px; border: none; border-radius: 4px; cursor: pointer; margin-top: 15px; }
        </style>
    </head>
    <body>
        <h1>AMMANN COUNTER CONTROL</h1>
        <p style="text-align:center; color:#94a3b8; margin-bottom:20px;">Type new rates and tap save</p>
        <form method="POST">
    """
    # Dynamically generate entry inputs for all currencies
    for key, val in live_rates.items():
        label_text = key.replace("_", " ")
        admin_form += f'<div class="row"><label>{label_text}:</label><input type="text" name="{key}" value="{val}"></div>'
        
    admin_form += """
            <button type="submit">SAVE AND UPDATE TV BOARD</button>
        </form>
    </body>
    </html>
    """
    return render_template_string(admin_form)

def get_windows_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('8.8.8.8', 1))
        ip = s.getsockname()[0]
    except Exception:
        ip = '127.0.0.1'
    finally:
        s.close()
    return ip

if __name__ == '__main__':
    my_ip = get_windows_ip()
    print("\n" + "="*60)
    print(" SUCCESS: Your Brand New Dashboard Control Server is live!")
    print(f" TV BILLBOARD LINK: http://{my_ip}:5000")
    print(f" COUNTER EDIT CONTROL LINK: http://{my_ip}:5000/admin")
    print("="*60 + "\n")
    app.run(host='0.0.0.0', port=5000, debug=False)
