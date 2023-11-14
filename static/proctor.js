var socket = io();

// On connect
socket.on('connect', function () {
	socket.emit('join', {uid: 'proc'});
});

// Handle disconnection with server
socket.on('disconnect', function () {
	window.alert('1x0: Backend Disconnected');
});

socket.on('new_result', function (data) {
	data = data.data;
	if (document.querySelectorAll("#test-" + data.uid).length > 0) {
		console.log(data.uid);
		document.querySelector("#test-"+data.uid + " .test-id").innerHTML = data.uid;
		document.querySelector("#test-"+data.uid + " .trial").innerHTML = data.trial.toUpperCase() + " ⋅ " + data.score + "ms";
		document.querySelector("#test-"+data.uid + " .status").innerHTML = "Online";
		document.querySelector("#test-"+data.uid + " .status").classList.add("online");
		return;
	}

	document.getElementById("current-sessions").innerHTML =
		`
			<div id="test-${data.uid}" class="session">
				<span class="test-id">${data.uid}</span>
				<span class="trial">${data.trial.toUpperCase()} ⋅ ${data.score}ms</span>
				<span class="status online">Online</span>
			</div>
 		` + document.getElementById("current-sessions").innerHTML;
});

socket.on('finalized', function (data) {
	location.reload();
});



const deleteButtons = document.querySelectorAll(".delete-button");

for (let i = 0; i < deleteButtons.length; i++) {
	deleteButtons[i].addEventListener('click', (e) => {
		var deleteTarget = e.target.parentNode.id.split("-")[1];
		socket.emit('delete_data', {testID: deleteTarget});
		e.target.parentNode.remove();
	});
}

// const exportButtons = document.querySelectorAll(".export");

// for (let i = 0; i < exportButtons.length; i++) {
// 		exportButtons[i].addEventListener('click', (e) => {
// 		exportData(e.target.parentNode.);
// 	});
// }

// function exportData(filename, text) {
// 	var element = document.createElement('a');
// 	element.setAttribute('href', 'data:text/plain;charset=utf-8,' + encodeURIComponent(text));
// 	element.setAttribute('download', filename);

// 	element.style.display = 'none';
// 	document.body.appendChild(element);

// 	element.click();

// 	document.body.removeChild(element);
// }


document.getElementById("debug").addEventListener('click', () => {
	if (document.getElementById('debug').checked) {
		var el = document.querySelectorAll('*');
		for(var i = 0; i < el.length; i++){
			el[i].style.outline = 'royalblue dashed 1px';	
		}

		var debugData = document.querySelectorAll(".debug");

		for (let i = 0; i < debugData.length; i++) {
			debugData[i].style.visibility = 'visible';
		}
	} else {
		var el = document.querySelectorAll('*');
		for(var i = 0; i < el.length; i++){
			el[i].style.outline = '';
		}

		var debugData = document.querySelectorAll(".debug");

		for (let i = 0; i < debugData.length; i++) {
			debugData[i].style.visibility = 'hidden';
		}
	}
});