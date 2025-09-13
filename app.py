from flask import Flask, render_template


app=Flask (__name__)

@app.route('/')
def registro ():
 return render_template('registro.html') 

@app.route('/pag2')
def inicio ():
 return render_template('pag2.html') 

@app.route('/pagn3')
def principal ():
 return render_template('pagn3.html') 

@app.route('/pag4')
def roomis ():
 return render_template('pag4.html') 

@app.route('/pag5')
def propio ():
 return render_template('pag5.html') 

@app.route('/pag6')
def descripcion ():
 return render_template('pag6.html') 

@app.route('/pag7')
def cuestionario ():
 return render_template('pag7.html') 

if __name__ == '__main__':
    app.run(debug=True)



 
