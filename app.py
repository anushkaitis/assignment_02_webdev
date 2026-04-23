

from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = 'event_mgmt_secret_key'


events = [
    {'id': 1, 'name': 'Tech Summit 2025', 'date': '2025-08-10', 'time': '10:00 AM', 'venue': 'City Convention Centre', 'description': 'A premier tech conference with industry leaders.', 'image': 'https://images.unsplash.com/photo-1540575467063-178a50c2df87?w=400', 'rsvp': 0},
    {'id': 2, 'name': 'Music Fest', 'date': '2025-08-20', 'time': '6:00 PM', 'venue': 'Open Air Stadium', 'description': 'Live performances by top artists across genres.', 'image': 'https://images.unsplash.com/photo-1470229722913-7c0e2dbbafd3?w=400', 'rsvp': 0},
    {'id': 3, 'name': 'Startup Expo', 'date': '2025-09-05', 'time': '9:00 AM', 'venue': 'Innovation Hub', 'description': 'Showcase of emerging startups and networking.', 'image': 'https://images.unsplash.com/photo-1515187029135-18ee286d815b?w=400', 'rsvp': 0},
    {'id': 4, 'name': 'Art & Culture Fair', 'date': '2025-09-15', 'time': '11:00 AM', 'venue': 'Heritage Museum', 'description': 'Celebrating local art, crafts, and performances.', 'image': 'https://images.unsplash.com/photo-1556742049-0cfed4f6a45d?w=400', 'rsvp': 0},
]

next_id = 5  


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/events')
def event_list():
    return render_template('events.html', events=events)


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        event_id = request.form.get('event_id')
        tickets = request.form.get('tickets')

        
        if not all([name, email, phone, event_id, tickets]):
            flash('All fields are required.', 'error')
            return redirect(url_for('register'))

        
        for event in events:
            if str(event['id']) == event_id:
                event['rsvp'] += int(tickets)

        flash(f'Registration successful! Welcome, {name}.', 'success')
        return redirect(url_for('event_list'))

    return render_template('register.html', events=events)




@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        if request.form.get('password') == 'admin123':
            session['admin'] = True
            return redirect(url_for('admin'))
        flash('Incorrect password.', 'error')
    return render_template('admin_login.html')


@app.route('/admin/logout')
def admin_logout():
    session.pop('admin', None)
    return redirect(url_for('index'))


@app.route('/admin')
def admin():
    if not session.get('admin'):
        return redirect(url_for('admin_login'))
    return render_template('admin.html', events=events)


@app.route('/admin/add', methods=['POST'])
def admin_add():
    if not session.get('admin'):
        return redirect(url_for('admin_login'))
    global next_id
    events.append({
        'id': next_id,
        'name': request.form.get('name'),
        'date': request.form.get('date'),
        'time': request.form.get('time'),
        'venue': request.form.get('venue'),
        'description': request.form.get('description'),
        'image': request.form.get('image') or 'https://images.unsplash.com/photo-1540575467063-178a50c2df87?w=400',
        'rsvp': 0,
    })
    next_id += 1
    flash('Event added successfully!', 'success')
    return redirect(url_for('admin'))


@app.route('/admin/edit/<int:event_id>', methods=['GET', 'POST'])
def admin_edit(event_id):
    if not session.get('admin'):
        return redirect(url_for('admin_login'))
    event = next((e for e in events if e['id'] == event_id), None)
    if not event:
        flash('Event not found.', 'error')
        return redirect(url_for('admin'))
    if request.method == 'POST':
        event['name'] = request.form.get('name')
        event['date'] = request.form.get('date')
        event['time'] = request.form.get('time')
        event['venue'] = request.form.get('venue')
        event['description'] = request.form.get('description')
        event['image'] = request.form.get('image') or event['image']
        flash('Event updated successfully!', 'success')
        return redirect(url_for('admin'))
    return render_template('admin_edit.html', event=event)


@app.route('/admin/delete/<int:event_id>')
def admin_delete(event_id):
    if not session.get('admin'):
        return redirect(url_for('admin_login'))
    global events
    events = [e for e in events if e['id'] != event_id]
    flash('Event deleted.', 'success')
    return redirect(url_for('admin'))


if __name__ == '__main__':
    app.run(debug=True)