function updateUI(data) {
     let carts = document.getElementsByClassName('cart-counter');
    for (let c of carts)
        c.innerText = data.total_quantity;

    let amounts = document.getElementsByClassName('cart-amount');
    for (let c of amounts)
        c.innerText = data.total_amount.toLocaleString('en');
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
        updateUI(data);
    })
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
       updateUI(data);
    })
}

function deleteCart(id) {
    if (confirm("Bạn chắc chắn xóa không?") == true) {
         fetch(`/api/carts/${id}`, {
            method: 'delete'
        }).then(res => res.json()).then(data => {
           updateUI(data);

           let e = document.getElementById(`cart${id}`);
           e.style.display = 'none';
        })
    }

}