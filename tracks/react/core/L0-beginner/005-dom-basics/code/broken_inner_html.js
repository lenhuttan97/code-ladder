const comment = 'Ngon! <img src="khong-co.png" onerror="console.log(\'code lạ đã chạy\')">';

document.querySelector("#unsafe").innerHTML = comment;
document.querySelector("#safe").textContent = comment;
