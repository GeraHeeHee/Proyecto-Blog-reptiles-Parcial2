# uvicorn main:app --reload
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

app = FastAPI()

# Configuración mandatoria de Middleware CORS (Igual a la imagen provista)
origins = [
    "http://localhost:5500",
    "http://192.168.56.1:5500",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Clase/Modelo para representar de forma limpia la estructura de un Reptil
class Reptil(BaseModel):
    id: int
    nombre: str
    categoria: str
    titulo: str
    descripcion: str
    contenido_extra: str
    habitat: str
    dieta: str
    imagen: str
    imagen_extra: str
    badge_class: str

reptiles_db: List[Reptil] = [
    Reptil(
        id=1,
        nombre="Anaconda",
        categoria="Serpientes",
        titulo="Acechadoras reptantes",
        descripcion="Animales sin extremidades moviéndose a través del terreno, descubre cómo lo hacen.",
        contenido_extra="Grandes, peligrosas, temidas y populares. Son muchos los adjetivos que rodean a las anacondas, ya que se trata de una especie de serpiente que se ha hecho muy conocida en el mundo. ",
        habitat="La anaconda habita una vasta área de sistemas fluviales tropicales y pantanos en Sudamérica, al este de los Andes. Esta región cálida y húmeda, con su densa vegetación, ofrece un hábitat excelente para una serpiente tan grande, que se adapta perfectamente a este entorno. A la anaconda le gusta estar dentro o cerca del agua y pasa gran parte del tiempo en las aguas turbias que le sirven de camuflaje y soporte para su enorme cuerpo.",
        dieta="En sus hábitats naturales, su dieta puede incluir jabalíes, venados, aves, tortugas, capibaras, caimanes e incluso jaguares. No son cazadores muy activos, sino que prefieren acechar a sus presas mientras nadan o se acercan al agua a beber.",
        imagen="https://preview.redd.it/do-you-find-anacondas-pretty-compared-to-other-snake-species-v0-vo4b7hj7kmbe1.jpeg?auto=webp&s=22182a8b614c8db1ea876551f285f028b01619b7",
        imagen_extra="https://www.lorenzoexpeditions.com/wp-content/uploads/2025/07/Anaconda-verde-del-Amazonas.webp",
        badge_class="bg-success"
    ),
    Reptil(
        id=2,
        nombre="Dragón de Komodo",
        categoria="Lagartos",
        titulo="Dragones terrestres",
        descripcion="Exploramos el hábitat y las técnicas de caza del lagarto más grande y poderoso del mundo viviente.",
        contenido_extra="Los dragones de Komodo son lagartos grandes con colas largas, cuellos fuertes y ágiles y extremidades robustas. Sus lenguas son amarillas y bifurcadas. Los adultos tienen un color de piedra casi uniforme con escamas grandes y distintivas, mientras que los juveniles pueden mostrar un color y un patrón más vibrantes.",
        habitat="Los dragones de Komodo se limitan a unas pocas islas indonesias del grupo Lesser Sunda, incluidas Rintja, Padar y Flores, y por supuesto la isla de Komodo, la más grande con 22 millas (35 kilómetros) de largo. No se les ha visto en la isla de Padar desde los años 70. Viven en bosques de sabana tropical, pero su distribución es amplia en las islas, desde la playa hasta la cima de las crestas.",
        dieta="Los dragones de Komodo comen casi cualquier tipo de carne y buscan cadáveres o acechan animales que varían en tamaño desde pequeños roedores hasta grandes búfalos de agua. Las crías se alimentan principalmente de pequeños lagartos e insectos, así como de serpientes y pájaros. Si viven hasta los 5 años, pasan a presas más grandes, como roedores, monos, cabras, jabalíes y ciervos (la comida más popular). Estos reptiles son depredadores terciarios en la cima de su cadena alimentaria y también son caníbales.",
        imagen="https://cdn0.ecologiaverde.com/es/posts/1/3/6/por_que_el_dragon_de_komodo_esta_en_peligro_de_extincion_1631_600.webp",
        imagen_extra="https://ichef.bbci.co.uk/ace/ws/624/amz/worldservice/live/assets/images/2016/02/26/160226212548_dragon_komodo_2_624x351_waterframealamy_nocredit.jpg.webp",
        badge_class="bg-danger"
    ),
    Reptil(
        id=3,
        nombre="Tortuga Marina",
        categoria="Tortugas",
        titulo="Navegantes Ancestrales",
        descripcion="Las tortugas marinas viajan miles de kilómetros por el océano. Conoce su ciclo de vida y los riesgos que enfrentan.",
        contenido_extra="Las tortugas marinas son reptiles y son de sangre fría. Las tortugas marinas pueden adaptar su temperatura corporal de acuerdo a la temperatura en el ambiente. En ocasiones, cuando la tortuga quiere aumentar su temperatura, nada muy rápido y, en cambio, para enfriarse se sumerge a áreas más profundas. Se pueden observar en todos los océanos y mares del mundo, en especial en la zona tropical.",
        habitat="Los adultos de la mayoría de las especies se encuentran en aguas costeras poco profundas, bahías, lagunas y estuarios. Algunos también se aventuran en mar abierto. Se pueden encontrar juveniles de algunas especies en bahías y estuarios, así como en el mar. (Consulte la tabla a continuación para obtener descripciones del hábitat de cada especie)",
        dieta="Las tortugas marinas son omnívoras y su alimentación depende de yerbas marinas, algas, esponjas, moluscos, crustáceos, peces y corales, que le aportan calcio para fortalecer el caparazón. Algunas tortugas se caracterizan por ser más carnívoras ya que comen en su mayoría pequeños vertebrados, pulpos y medusas. En ocasiones, las tortugas pueden comer en un día la misma cantidad de alimento que su peso corporal.",
        imagen="https://images.unsplash.com/photo-1437622368342-7a3d73a34c8f?w=500",
        imagen_extra="https://www.mundotortugas.com/wp-content/uploads/2018/07/Tortugas-marinas-y-estructura-social.jpg",
        badge_class="bg-info"
    )
]

# --- ENDPOINTS / RUTAS ---

# Endpoint GET para consultar todos los reptiles (Devuelve JSON válido)
@app.get("/api/reptiles", response_model=List[Reptil])
def obtener_todos_los_reptiles():
    return reptiles_db

# Endpoint POST para procesar el formulario de contacto funcional
@app.post("/api/contacto")
def procesar_contacto(datos: dict):
    # Aquí se recibirían los datos estructurados del formulario en el Servidor
    return {"status": "ok", "message": f"Gracias {datos.get('nombre')}, recibimos tu mensaje."}

@app.get("/api/reptil", response_model=Reptil)
def obtener_reptil_por_nombre(nombre: str):
    # Buscamos en nuestra base de datos simulada (Lista de objetos)
    for reptil in reptiles_db:
        if reptil.nombre.lower() == nombre.lower():
            return reptil
            
    from fastapi import HTTPException
    raise HTTPException(status_code=404, detail="Reptil no encontrado en el ecosistema digital")