from entidades.comentario import Comentario
from entidades.publicación import Publicación
from entidades.usuario import Usuario
from datetime import datetime

user = Usuario("Bryan",
               "bryancito777",
               "bryan@gmail.com")

user2 = Usuario("Gael Rdz",
                "Gael007",
                "gael@gmail.com")

user3 = Usuario("Silman",
                "Sil1111",
                "Silman@gmail.com")

comentario1 = Comentario("Que bueno jaja",
                         2,
                         30,
                         user2,
                        datetime.now())

comentario2 = Comentario("¿Por qué no me invitaste?",
                         100,
                         20,
                         user2,
                         datetime.now())

comentarios = [comentario1, comentario2]


publi1 = Publicación("Aquí en la playa",
                     "Estoy en la playa Carmen tomando el sol jaja",
                    datetime.now(),
                    user,
                    comentarios)

print("Jijija")