export function throttle(func, delay) {
	let timeoutId;
	let lastExecTime = 0;

	return function (...args) {
		const currentTime = Date.now();
		const elapsed = currentTime - lastExecTime;

		const execute = function () {
			func.apply(this, args);
			lastExecTime = currentTime;
		};

		clearTimeout(timeoutId);

		if (elapsed > delay) {
			execute();
		} else {
			timeoutId = setTimeout(execute, delay - elapsed);
		}
	};
}

export function debounce(func, delay) {
	let timeoutId;

	return function (...args) {
		clearTimeout(timeoutId);

		timeoutId = setTimeout(() => {
			func.apply(this, args);
		}, delay);
	};
}

export function addCustomClickEvent(element, callback) {
	var isTouchDevice = "ontouchstart" in window || navigator.msMaxTouchPoints;
	var eventName = isTouchDevice ? "touchend" : "click";

	element.addEventListener(eventName, function (event) {
		// 阻止默认事件，以避免重复触发其他点击事件（例如，对于移动设备上的链接）
		event.preventDefault();

		// 调用回调函数
		callback(event);
	});
}

export function fetch_data(form, url, method) {
	console.log(form);
	if (!(form instanceof HTMLElement)) {
		console.log("错误");
	}
	form.addEventListener("submit", function (event) {
		event.preventDefault();

		const formData = new FormData(form);

		fetch(url, {
			method: method,
			body: formData,
		})
			.then(response => response.json())
			.then(data => {
				console.log(form.parentNode);
				form.parentNode.textContent = "成功发送"
			})
			.catch(error => {
				console.error(error);
			});
	});
}
