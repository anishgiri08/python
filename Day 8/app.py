from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Global Variable Array Type
name = []
address = []
contact = []

# Index Page
@app.route('/')
def home():
    return render_template('index.html', name=name, address=address, contact=contact)
    # return render_template('index.html', items=items)

#Add Datas in Array
@app.route('/add', methods=['POST'])
def add():
    addname = request.form['name']
    addaddress = request.form['address']
    addcontact = request.form['contact']

    name.append(addname)
    address.append(addaddress)
    contact.append(addcontact)

    return redirect('/')

@app.route('/edit/<int:id>', methods = ['GET'])
def edit(id):
    return render_template('edit.html', id=id, name=name[id], address=address[id], contact=contact[id])

@app.route('/update/<int:id>', methods=['POST'])
def update(id):
    name[id] = request.form['name']
    address[id] = request.form['address']
    contact[id] = request.form['contact']
    return redirect('/')

@app.route('/delete/<int:id>', methods=['GET'])
def delete(id):
    return render_template('delete.html', id=id, name=name[id], address=address[id], contact=contact[id])

@app.route('/delete/<int:id>', methods=['POST'])
def delete_confirm(id):
    name.pop(id)
    address.pop(id)
    contact.pop(id)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)