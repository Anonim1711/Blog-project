function add_like(blog_id){

    url = `/add_like/${blog_id}/`;

    fetch(url)
    .then(response => {
        if (!response.ok) {
        throw new Error('Network response was not ok');
        }
        return response.json(); // or response.text() for plain text
    })
    .then(data => {

        elem = document.getElementById("like_count");
        elem.innerHTML = `like ${data['like']}`;

        elem1 = document.getElementById("dislike_count");
        elem1.innerHTML = `dislike ${data['dislike']}`;
    })
    .catch(error => {
        console.error('There was a problem with the fetch operation:', error);
    });
}

function dis_like(blog_id){

    url = `/dis_like/${blog_id}/`;

    fetch(url)
    .then(response => {
        if (!response.ok) {
        throw new Error('Network response was not ok');
        }
        return response.json(); // or response.text() for plain text
    })
    .then(data => {

        elem = document.getElementById("dislike_count");
        elem.innerHTML = `dislike ${data['dislike']}`;
    
        elem1 = document.getElementById("like_count");
        elem1.innerHTML = `like ${data['like']}`;
    })
    .catch(error => {
        console.error('There was a problem with the fetch operation:', error);
    });
}


function reply(comment_id, comment_text) {
    
    container = document.getElementById('reply_box');

    container.style.display = 'block'
    container.innerHTML = comment_text

    document.getElementById('reply_id').value = comment_id;

}

function mark_favourite(blog_id) {

    url = `/mark_favourite/${blog_id}/`;

    fetch(url)
    .then(response => {
        if (!response.ok) {
        throw new Error('Network response was not ok');
        }
        return response.json(); // or response.text() for plain text
    })
    .catch(error => {
        console.error('There was a problem with the fetch operation:', error);
    });
}

function add_like_comment(comment_id){

    url = `/add_like_comment/${comment_id}/`;

    fetch(url)
    .then(response => {
        if (!response.ok) {
        throw new Error('Network response was not ok');
        }
        return response.json(); // or response.text() for plain text
    })
    .then(data => {

        elem = document.getElementById(`like_comment_${comment_id}`);
        elem.innerHTML = `like_comment ${data['like_comment']}`;

        elem1 = document.getElementById(`dislike_comment_${comment_id}`);
        elem1.innerHTML = `dislike_comment ${data['dislike_comment']}`;
    })
    .catch(error => {
        console.error('There was a problem with the fetch operation:', error);
    });
}

function dis_like_comment(comment_id){

    url = `/dis_like_comment/${comment_id}/`;

    fetch(url)
    .then(response => {
        if (!response.ok) {
        throw new Error('Network response was not ok');
        }
        return response.json(); // or response.text() for plain text
    })
    .then(data => {

        elem = document.getElementById(`dislike_comment_${comment_id}`);
        elem.innerHTML = `dislike_comment ${data['dislike_comment']}`;
    
        elem1 = document.getElementById(`like_comment_${comment_id}`);
        elem1.innerHTML = `like_comment ${data['like_comment']}`;
    })
    .catch(error => {
        console.error('There was a problem with the fetch operation:', error);
    });
}