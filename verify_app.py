from app import create_app

app = create_app()
with app.test_client() as client:
    paths = ['/', '/about', '/projects', '/certification', '/skills', '/achievements', '/contact']
    for path in paths:
        resp = client.get(path)
        print(path, resp.status_code)
    resp = client.post('/api/contact', json={
        'name': 'Test',
        'email': 'test@example.com',
        'subject': 'Hello',
        'message': 'Hello world',
    })
    print('/api/contact', resp.status_code, resp.get_json())
