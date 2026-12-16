function updateCartUI(data) {
    let elements = document.getElementsByClassName('cart-counter');
        for (let e of elements)
            e.innerText = data.total_quantity;

        elements = document.getElementsByClassName('cart-amount');
        for (let e of elements)
            e.innerText = data.total_amount.toLocaleString('en');
}

function addToCart(id, name, price) {
    fetch('/api/carts', {
        method: 'post',
        body: JSON.stringify({
            'id': id,
            'name': name,
            'price': price
        }),
        headers: {
            'Content-Type': 'application/json'
        }
    }).then(res => res.json()).then(data => {
        updateCartUI(data);
    });
}

function updateCart(id, obj) {
    fetch(`/api/carts/${id}`, {
        method: 'put',
        body: JSON.stringify({
            'quantity': obj.value
        }),
        headers: {
            'Content-Type': 'application/json'
        }
    }).then(res => res.json()).then(data => {
        updateCartUI(data);
    })
}

function deleteCart(id) {
    if (confirm("Bạn chắc chắn xóa không?") === true) {
        fetch(`/api/carts/${id}`, {
            method: 'delete'
        }).then(res => res.json()).then(data => {
            updateCartUI(data);

            let e = document.getElementById(`cart${id}`);
            e.style.display = 'none';
        })
    }


}

function pay() {
    if (confirm("Bạn chắc chắn thanh toán không?") === true) {
        fetch('/api/pay', {
            method: 'post'
        }).then(res => res.json()).then(data => {
            if (data.status === 200)
                location.reload();
            else
                alert('Hệ thông đang bị lỗi, do: ' + data.err_msg);
        });
    }
}

function drawChart(data, labels, title, type='pie', canvasId='myChart') {
    const ctx = document.getElementById(canvasId);

    let colors = [];
    for (let i = 0; i < data.length; i++)
        colors.push(`rgb(${parseInt(Math.random()*255)}, ${parseInt(Math.random()*255)}, ${parseInt(Math.random()*255)})`);

    new Chart(ctx, {
      type: type,
      data: {
        labels: labels,
        datasets: [{
          label: title,
          data: data,
          borderWidth: 1,
          backgroundColor: colors
        }]
      },
      options: {
        scales: {
          y: {
            beginAtZero: true
          }
        }
      }
    });
}