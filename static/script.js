var socket = io();
const MAX_WAIT_TIME = 7000;
const MIN_WAIT_TIME = 1000;

var startTime;

// On connect
socket.on('connect', function () {
	socket.emit('join', {uid: uid});
});

// Handle disconnection with server
socket.on('disconnect', function () {
	document.querySelectorAll(".main-menu")[0].style.display='block';
	document.querySelectorAll(".main-menu")[0].style.backgroundColor = '#DB4437';
	document.querySelectorAll(".main-menu .container h1")[0].innerHTML = 'Error 0x0';
	document.querySelectorAll(".main-menu .container p")[0].innerHTML = 'Alert the proctor IMMEDIATELY';
});

const interaction = document.getElementById("interaction");
var instPassed = false;
const totalRounds = 10;
var roundNum = 0;


interaction.addEventListener('click', function (e) {
	if (!instPassed) {
		instPassed = true;
		document.querySelectorAll(".main-menu")[0].style.display='none';
		initiateRound();
		return;
	} 

	var endTime = new Date().getTime();

	
	socket.emit("partial_result", {uid: uid, score: endTime-startTime, trial: trial});
	if (roundNum < totalRounds) {
		document.getElementById("next").style.display = 'block';
		document.getElementById("next").addEventListener('click', initiateRound, true);
		interaction.style.pointerEvents = 'none';
	} else {
		socket.emit('finalize_trial', {uid: uid, trial: trial});
		document.querySelector(".end-screen").style.display = 'block';
		interaction.remove();
	}
});



function sleep(ms) {
	return new Promise(resolve => setTimeout(resolve, ms));
}

function activateInteractionPanel () {
	interaction.style.pointerEvents = 'auto';
	interaction.style.backgroundColor = 'white';
	document.getElementById("center").style.backgroundColor = 'black';
}

function initiateRound() {
	roundNum++;
	document.getElementById("next").style.display = 'none';
	document.getElementById("next").removeEventListener('click', initiateRound, true);
	interaction.style.pointerEvents = 'none';
	interaction.style.backgroundColor = 'black';
	document.getElementById("center").style.backgroundColor = 'white';
	document.getElementById("center").innerHTML = roundNum.toString();
	
	const waitTime = Math.floor(Math.random() * (MAX_WAIT_TIME - MIN_WAIT_TIME + 1)) + MIN_WAIT_TIME;
	sleep(waitTime).then(() => {
		activateInteractionPanel();
		startTime = new Date().getTime();
	});
}