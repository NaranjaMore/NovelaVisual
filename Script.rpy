# Coloca el código de tu juego en este archivo.

# Declara los personajes usados en el juego como en el ejemplo:

define M = Character("Mary", color="#d3298f")
define A = Character("Alguien", color="#5b5b5bff")

# El juego comienza aquí.

label start:

    # Muestra una imagen de fondo: Aquí se usa un marcador de posición por
    # defecto. Es posible añadir un archivo en el directorio 'images' con el
    # nombre "bg room.png" or "bg room.jpg" para que se muestre aquí.

    play music "viento.wav"

    scene bg cielo
    with fade

    "mmm..."

    scene bg islac1
    with dissolve

    # Muestra un personaje: Se usa un marcador de posición. Es posible
    # reemplazarlo añadiendo un archivo llaSmado "eileen happy.png" al directorio
    # 'images'.

    #show eileen happy

    # Presenta las líneas del diálogo.

    "..."
    "La vista es bonita... extrañaré este pueblo..."
    "todo el colegio paso muy rapido, ya parecen embarazos adolescentes jaja..."
    "mal chiste, en fin"
    "y ahora que?, solo tengo un año para decidir que haré..."
    "bueno eso dicen, veremos que tal será este ultimo año del colegio!"

    A "Gracias..."
    A "mama..."

    play sound "pisadasHierba.ogg"
    window hide
    pause 4.0 
    window show

    "..."
    "???"
    "quien será"

    play sound "reloj.ogg"
    window hide
    pause 2.0 
    window show

    "ahhh!!!..."
    "es tarde, no me dejarán entrar al aula"



    # Finaliza el juego:

    return
webotes pe dwaadwdawdawawd soy pe
"QUE RIKO CACHO"