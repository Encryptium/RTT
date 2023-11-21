from flask import Flask, render_template, request, make_response
from flask_socketio import SocketIO, emit, join_room, send
import sqlite3
import ast
import os
import csv
import io

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ['SECRET_KEY']
socket = SocketIO(app)
proctor_address = 'proc'

@socket.on('join')
def initiate_subject_connection(data):
	room = data['uid']
	join_room(room)
	print("joined session with uid: " + room)
	send(data, to=room)

@socket.on('partial_result')
def log_partial(data):
	uid = data['uid']
	single_score = data['score']
	trial = data['trial'].lower()
	conn = sqlite3.connect('db.sqlite3')
	c = conn.cursor()
	stored_results = ast.literal_eval(c.execute(f"SELECT {trial} FROM results WHERE uid = ?",(uid,)).fetchone()[0])
	stored_results.append(single_score)
	c.execute(f"UPDATE results SET {trial} = ? WHERE uid = ?",(str(stored_results), uid))
	conn.commit()
	conn.close()
	send(data, to=uid)
	emit('new_result', {'data': data}, to=proctor_address)

@socket.on('finalize_trial')
def finalize(data):
	uid = data['uid']
	trial = data['trial'].lower()

	conn = sqlite3.connect('db.sqlite3')
	c = conn.cursor()
	stored_results = ast.literal_eval(c.execute(f"SELECT {trial} FROM results WHERE uid = ?",(uid,)).fetchone()[0])
	avg = 0
	for i in stored_results:
		avg += i
	avg = avg / len(stored_results)
	
	c.execute(f"UPDATE results SET {trial+'_result'} = ? WHERE uid = ?",(avg, uid))
	conn.commit()
	conn.close()
	send("success", to=uid)
	emit('finalized', {'data': data}, to=proctor_address)

@socket.on('delete_data')
def deleteData(data):
	testID = data['testID']
	conn = sqlite3.connect('db.sqlite3')
	c = conn.cursor()
	c.execute("DELETE FROM results WHERE uid = ?",(testID,))
	conn.commit()
	conn.close()

@app.route('/')
def index():
	return render_template('index.html')


@app.route('/start', methods=['POST'])
def start():
	uid = request.form.get("uid")
	name = request.form.get("name")
	trial = request.form.get("trial").lower()
	conn = sqlite3.connect('db.sqlite3')
	c = conn.cursor()
	if trial == "w":
		c.execute("INSERT INTO results (uid, name) VALUES (?, ?)",(uid, name))
	conn.commit()
	conn.close()
	return render_template('rtt.html', uid=uid, trial=trial)

@app.route('/proctor')
def proctor_view():
	conn = sqlite3.connect('db.sqlite3')
	c = conn.cursor()
	completed_participants = c.execute("SELECT * FROM results").fetchall()
	return render_template('proctor.html', completed_participants=completed_participants)

@app.route('/proctor/data')
def download_data():
	conn = sqlite3.connect('db.sqlite3')
	c = conn.cursor()
	data = c.execute("SELECT * FROM results").fetchall()
	conn.commit()
	conn.close()

	with open('Results.csv', 'w', newline='') as f:
		writer = csv.writer(f)
		writer.writerow(['Test ID', "Name", "White RAW", "Red RAW", "Green RAW", "Blue RAW", "Orange RAW", "White Avg", "Red Avg", "Green Avg", "Blue Avg", "Orange Avg"])
		writer.writerows(data)

	for i in data:
		with open(f'individual_results/{i[0]}-{i[1]}.csv', 'w', newline='') as f:
			writer = csv.writer(f)
			writer.writerow(['Test ID', "Name", "White RAW", "Red RAW", "Green RAW", "Blue RAW", "Orange RAW", "White Avg", "Red Avg", "Green Avg", "Blue Avg", "Orange Avg"])
			writer.writerow(i)

	si = io.StringIO()
	cw = csv.writer(si)
	cw.writerow(['Test ID', "Name", "White RAW", "Red RAW", "Green RAW", "Blue RAW", "Orange RAW", "White Avg", "Red Avg", "Green Avg", "Blue Avg", "Orange Avg"])
	cw.writerows(data)
	output = make_response(si.getvalue())
	output.headers["Content-Disposition"] = "attachment; filename=Results.csv"
	output.headers["Content-type"] = "text/csv"
	return output

@app.route('/proctor/data/<uid>')
def download_individual_data(uid):
	conn = sqlite3.connect('db.sqlite3')
	c = conn.cursor()
	data = c.execute("SELECT * FROM results WHERE uid = ?", (uid,)).fetchall()
	conn.commit()
	conn.close()

	with open('Results.csv', 'w', newline='') as f:
		writer = csv.writer(f)
		writer.writerow(['Test ID', "Name", "White RAW", "Red RAW", "Green RAW", "Blue RAW", "Orange RAW", "White Avg", "Red Avg", "Green Avg", "Blue Avg", "Orange Avg"])
		writer.writerows(data)

	si = io.StringIO()
	cw = csv.writer(si)
	cw.writerow(['Test ID', "Name", "White RAW", "Red RAW", "Green RAW", "Blue RAW", "Orange RAW", "White Avg", "Red Avg", "Green Avg", "Blue Avg", "Orange Avg"])
	cw.writerows(data)
	output = make_response(si.getvalue())
	output.headers["Content-Disposition"] = f"attachment; filename={data[0][0]}-{data[0][1]}.csv"
	output.headers["Content-type"] = "text/csv"
	return output


if __name__ == '__main__':
	socket.run(app, host="0.0.0.0", port=8080, debug=False)