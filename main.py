import pygame
import random
import math
import json
import os

pygame.init()

# Inizializzazione del mixer audio
pygame.mixer.init()

# Aggiornamento del volume musicale
def aggiorna_volume_musica():
    volume_effettivo = (
        volume_musica / 100
    ) * (
        volume_generale / 100
    )

    pygame.mixer.music.set_volume(volume_effettivo)

# Caricamento della musica dell'hub
pygame.mixer.music.load("assets/sounds/musica_hub.mp3")

# Avvio della musica dell'hub
pygame.mixer.music.play(-1)

# Memorizzazione della musica attualmente riprodotta
musica_corrente = "hub"

# Attivazione del fullscreen alla risoluzione nativa del monitor
schermo = pygame.display.set_mode(
    (0, 0),
    pygame.FULLSCREEN,
    vsync=1
)

# Riferimento alla finestra fullscreen reale
schermo_finestra = schermo

# Recupero delle dimensioni effettive dello schermo
larg, alt = schermo.get_size()

# Titolo del gioco
pygame.display.set_caption("Roguelike")

# Creazione della superficie dell'interfaccia
# Le dimensioni corrispondono a quelle della finestra
superficie_interfaccia = pygame.Surface(
    (larg, alt),
    pygame.SRCALPHA
)

# Fattori di ridimensionamento dell'interfaccia
scala_x = larg / 960
scala_y = alt / 640

# Fattore di zoom del mondo
fattore_zoom_mondo = 1.0

# Scala uniforme del mondo in base alla risoluzione
scala_mondo = min(scala_x, scala_y) * fattore_zoom_mondo

# Dimensioni virtuali del mondo calcolate in base al monitor
larghezza_mondo = round(larg / scala_mondo)
altezza_mondo = round(alt / scala_mondo)

# Creazione della superficie dedicata al mondo
# La trasparenza permette di sovrapporla al pavimento ad alta risoluzione
superficie_mondo = pygame.Surface(
    (larghezza_mondo, altezza_mondo),
    pygame.SRCALPHA
)

# Caricamento delle texture
texture_giocatore = pygame.image.load("assets/images/giocatore.png").convert_alpha()
texture_giocatore_originale_alta = texture_giocatore.copy()

# Frame della camminata del giocatore con pistola
texture_giocatore_camminata1 = pygame.image.load(
    "assets/images/giocatore_camminata1.png"
).convert_alpha()

# Frame dell'attacco con la pistola
texture_attacco_pistola = pygame.image.load(
    "assets/images/attacco_pistola.png"
).convert_alpha()

texture_giocatore2 = pygame.image.load("assets/images/giocatore2.png").convert_alpha()
texture_giocatore3 = pygame.image.load("assets/images/giocatore3.png").convert_alpha()
texture_giocatore4 = pygame.image.load("assets/images/giocatore4.png").convert_alpha()
texture_giocatore5 = pygame.image.load("assets/images/giocatore5.png").convert_alpha()
texture_pavimento = pygame.image.load("assets/images/pavimento.png").convert_alpha()
texture_albero = pygame.image.load("assets/images/albero.png").convert_alpha()
texture_statua = pygame.image.load("assets/images/statua.png").convert_alpha()
texture_statua_usata = pygame.image.load("assets/images/statua_usata.png").convert_alpha()
texture_fontana = pygame.image.load("assets/images/fontana.png").convert_alpha()
texture_libreria = pygame.image.load("assets/images/libreria.png").convert_alpha()
texture_portale = pygame.image.load("assets/images/portale.png").convert_alpha()
texture_nemico = pygame.image.load("assets/images/nemico.png").convert_alpha()

# Texture delle animazioni del nemico melee
texture_nemico_camminata1 = pygame.image.load(
    "assets/images/nemico_camminata1.png"
).convert_alpha()

texture_attacco_nemico = pygame.image.load(
    "assets/images/attacco_nemico.png"
).convert_alpha()

texture_nemico_ranged = pygame.image.load("assets/images/nemico_ranged.png").convert_alpha()

# Texture delle animazioni del nemico ranged
texture_nemico_ranged_camminata1 = pygame.image.load(
    "assets/images/nemico_ranged_camminata1.png"
).convert_alpha()

texture_attacco_nemico_ranged = pygame.image.load(
    "assets/images/attacco_nemico_ranged.png"
).convert_alpha()

texture_proiettile = pygame.image.load("assets/images/proiettile.png").convert_alpha()
texture_miniboss1 = pygame.image.load("assets/images/miniboss1.png").convert_alpha()
texture_miniboss2 = pygame.image.load("assets/images/miniboss2.png").convert_alpha()
texture_boss = pygame.image.load("assets/images/boss.png").convert_alpha()
texture_cassa = pygame.image.load("assets/images/cassa.png").convert_alpha()
texture_arma1_select = pygame.image.load("assets/images/arma1select.png").convert_alpha()
texture_arma2_select = pygame.image.load("assets/images/arma2select.png").convert_alpha()
texture_arma3_select = pygame.image.load("assets/images/arma3select.png").convert_alpha()
texture_arma4_select = pygame.image.load("assets/images/arma4select.png").convert_alpha()
texture_arma5_select = pygame.image.load("assets/images/arma5select.png").convert_alpha()
texture_fontana_usata = pygame.image.load("assets/images/fontana_usata.png").convert_alpha()
texture_proiettile_pistola = pygame.image.load("assets/images/proiettile_pistola.png").convert_alpha()
texture_proiettile_scettro = pygame.image.load("assets/images/proiettile_scettro.png").convert_alpha()
texture_proiettile_balestra = pygame.image.load("assets/images/proiettile_balestra.png").convert_alpha()
texture_exp = pygame.image.load("assets/images/exp.png").convert_alpha()
# Texture della sfera EXP media
texture_exp_media = pygame.image.load("assets/images/exp_media.png").convert_alpha()
texture_exp_grande = pygame.image.load("assets/images/exp_grande.png").convert_alpha()
texture_calamita = pygame.image.load("assets/images/calamita.png").convert_alpha()
texture_pozione = pygame.image.load("assets/images/pozione.png").convert_alpha()
texture_bacheca = pygame.image.load("assets/images/bacheca.png").convert_alpha()
texture_pc = pygame.image.load("assets/images/pc.png").convert_alpha()

# Conservazione delle texture originali ad alta risoluzione
texture_originali = {
    "giocatore": texture_giocatore,
    "giocatore_camminata1": texture_giocatore_camminata1,
    "attacco_pistola": texture_attacco_pistola,
    "giocatore2": texture_giocatore2,
    "giocatore3": texture_giocatore3,
    "giocatore4": texture_giocatore4,
    "giocatore5": texture_giocatore5,
    "pavimento": texture_pavimento,
    "albero": texture_albero,
    "statua": texture_statua,
    "statua_usata": texture_statua_usata,
    "fontana": texture_fontana,
    "libreria": texture_libreria,
    "portale": texture_portale,
    "nemico": texture_nemico,
    "nemico_camminata1": texture_nemico_camminata1,
    "attacco_nemico": texture_attacco_nemico,
    "nemico_ranged": texture_nemico_ranged,
    "nemico_ranged_camminata1": texture_nemico_ranged_camminata1,
    "attacco_nemico_ranged": texture_attacco_nemico_ranged,
    "proiettile": texture_proiettile,
    "miniboss1": texture_miniboss1,
    "miniboss2": texture_miniboss2,
    "boss": texture_boss,
    "cassa": texture_cassa,
    "arma1_select": texture_arma1_select,
    "arma2_select": texture_arma2_select,
    "arma3_select": texture_arma3_select,
    "arma4_select": texture_arma4_select,
    "arma5_select": texture_arma5_select,
    "fontana_usata": texture_fontana_usata,
    "proiettile_pistola": texture_proiettile_pistola,
    "proiettile_scettro": texture_proiettile_scettro,
    "proiettile_balestra": texture_proiettile_balestra,
    "exp": texture_exp,
    "exp_grande": texture_exp_grande,
    "exp": texture_exp,
    "exp_media": texture_exp_media,
    "exp_grande": texture_exp_grande,
    "calamita": texture_calamita,
    "pozione": texture_pozione,
    "bacheca": texture_bacheca,
    "pc": texture_pc
}

# Cache delle texture ridimensionate per il rendering
cache_texture_mondo = {}

# Funzione per ottenere una texture alla dimensione corretta
def ottieni_texture_mondo(nome, dimensione_logica):

    # Calcolo delle dimensioni effettive sullo schermo
    larghezza = max(1, round(dimensione_logica[0] * scala_mondo))
    altezza = max(1, round(dimensione_logica[1] * scala_mondo))

    # Identificativo della texture e delle sue dimensioni
    chiave = (nome, larghezza, altezza)

    # Controllo se la texture è già stata ridimensionata
    if chiave not in cache_texture_mondo:

        # Recupero della texture originale
        texture_originale = texture_originali[nome]

        # Ridimensionamento della texture originale
        cache_texture_mondo[chiave] = pygame.transform.smoothscale(
            texture_originale,
            (larghezza, altezza)
        )

    # Restituzione della texture
    return cache_texture_mondo[chiave]
    
# Ridimensionamento delle texture
texture_giocatore = pygame.transform.smoothscale(texture_giocatore, (50, 50))
texture_giocatore_originale = texture_giocatore.copy()

# Ridimensionamento dei frame del giocatore con pistola
texture_giocatore_camminata1 = pygame.transform.smoothscale(
    texture_giocatore_camminata1, (50, 50)
)

texture_attacco_pistola = pygame.transform.smoothscale(
    texture_attacco_pistola, (50, 50)
)

texture_giocatore2 = pygame.transform.smoothscale(texture_giocatore2, (50, 50))
texture_giocatore3 = pygame.transform.smoothscale(texture_giocatore3, (50, 50))
texture_giocatore4 = pygame.transform.smoothscale(texture_giocatore4, (50, 50))
texture_giocatore5 = pygame.transform.smoothscale(texture_giocatore5, (50, 50))
texture_pavimento = pygame.transform.smoothscale(texture_pavimento, (64, 64))
texture_albero = pygame.transform.smoothscale(texture_albero, (160, 192))
texture_statua = pygame.transform.smoothscale(texture_statua, (96, 128))
texture_statua_usata = pygame.transform.smoothscale(texture_statua_usata, (96, 128))
texture_fontana = pygame.transform.smoothscale(texture_fontana, (144, 144))
texture_libreria = pygame.transform.smoothscale(texture_libreria, (96, 128))
texture_portale = pygame.transform.smoothscale(texture_portale, (96, 96))
texture_nemico = pygame.transform.smoothscale(texture_nemico, (50, 50))

texture_nemico_camminata1 = pygame.transform.smoothscale(
    texture_nemico_camminata1, (50, 50)
)

texture_attacco_nemico = pygame.transform.smoothscale(
    texture_attacco_nemico, (50, 50)
)

texture_nemico_ranged = pygame.transform.smoothscale(texture_nemico_ranged, (50, 50))

texture_nemico_ranged_camminata1 = pygame.transform.smoothscale(
    texture_nemico_ranged_camminata1, (50, 50)
)

texture_attacco_nemico_ranged = pygame.transform.smoothscale(
    texture_attacco_nemico_ranged, (50, 50)
)

texture_proiettile = pygame.transform.smoothscale(texture_proiettile, (20, 20))
texture_miniboss1 = pygame.transform.smoothscale(texture_miniboss1, (75, 75))
texture_miniboss2 = pygame.transform.smoothscale(texture_miniboss2, (75, 75))
texture_boss = pygame.transform.smoothscale(texture_boss, (110, 110))
texture_cassa = pygame.transform.smoothscale(texture_cassa, (64, 64))
texture_arma1_select = pygame.transform.smoothscale(texture_arma1_select, (96, 96))
texture_arma2_select = pygame.transform.smoothscale(texture_arma2_select, (96, 96))
texture_arma3_select = pygame.transform.smoothscale(texture_arma3_select, (96, 96))
texture_arma4_select = pygame.transform.smoothscale(texture_arma4_select, (96, 96))
texture_arma5_select = pygame.transform.smoothscale(texture_arma5_select, (96, 96))
texture_fontana_usata = pygame.transform.smoothscale(texture_fontana_usata, (96, 96))
texture_proiettile_pistola = pygame.transform.smoothscale(texture_proiettile_pistola, (20, 20))
texture_proiettile_scettro = pygame.transform.smoothscale(texture_proiettile_scettro, (20, 20))
texture_proiettile_balestra = pygame.transform.smoothscale(texture_proiettile_balestra, (20, 20))

# Rimozione dello spazio trasparente intorno alle sfere EXP
texture_exp = texture_exp.subsurface(
    texture_exp.get_bounding_rect()
).copy()

texture_exp_media = texture_exp_media.subsurface(
    texture_exp_media.get_bounding_rect()
).copy()

texture_exp_grande = texture_exp_grande.subsurface(
    texture_exp_grande.get_bounding_rect()
).copy()

# Aggiornamento delle texture originali delle sfere EXP
texture_originali["exp"] = texture_originali["exp"].subsurface(
    texture_originali["exp"].get_bounding_rect()
).copy()

texture_originali["exp_media"] = texture_originali["exp_media"].subsurface(
    texture_originali["exp_media"].get_bounding_rect()
).copy()

texture_originali["exp_grande"] = texture_originali["exp_grande"].subsurface(
    texture_originali["exp_grande"].get_bounding_rect()
).copy()

texture_exp = pygame.transform.smoothscale(texture_exp, (24, 24))
texture_exp_media = pygame.transform.smoothscale(texture_exp_media, (32, 32))
texture_exp_grande = pygame.transform.smoothscale(texture_exp_grande, (40, 40))
texture_calamita = pygame.transform.smoothscale(texture_calamita, (32, 32))
texture_pozione = pygame.transform.smoothscale(texture_pozione, (32, 32))
texture_bacheca = pygame.transform.smoothscale(texture_bacheca, (96, 96))
texture_pc = pygame.transform.smoothscale(texture_pc, (96, 96))

# Maschere dei pixel visibili delle texture ambientali
maschere_texture_ambientali = {
    id(texture): pygame.mask.from_surface(texture, threshold=127)
    for texture in (
        texture_albero,
        texture_statua,
        texture_statua_usata,
        texture_fontana,
        texture_fontana_usata,
        texture_libreria,
        texture_portale,
        texture_cassa,
        texture_bacheca,
        texture_pc
    )
}

# Associazione tra texture ridimensionate e texture originali
texture_originali_render = {
    id(texture_giocatore): "giocatore",
    id(texture_giocatore_camminata1): "giocatore_camminata1",
    id(texture_attacco_pistola): "attacco_pistola",
    id(texture_giocatore_originale): "giocatore",
    id(texture_giocatore2): "giocatore2",
    id(texture_giocatore3): "giocatore3",
    id(texture_giocatore4): "giocatore4",
    id(texture_giocatore5): "giocatore5",
    id(texture_albero): "albero",
    id(texture_statua): "statua",
    id(texture_statua_usata): "statua_usata",
    id(texture_fontana): "fontana",
    id(texture_fontana_usata): "fontana_usata",
    id(texture_libreria): "libreria",
    id(texture_portale): "portale",
    id(texture_nemico): "nemico",
    id(texture_nemico_camminata1): "nemico_camminata1",
    id(texture_attacco_nemico): "attacco_nemico",
    id(texture_nemico_ranged): "nemico_ranged",
    id(texture_nemico_ranged_camminata1): "nemico_ranged_camminata1",
    id(texture_attacco_nemico_ranged): "attacco_nemico_ranged",
    id(texture_miniboss1): "miniboss1",
    id(texture_miniboss2): "miniboss2",
    id(texture_boss): "boss",
    id(texture_cassa): "cassa",
    id(texture_exp): "exp",
    id(texture_exp_media): "exp_media",
    id(texture_exp_grande): "exp_grande",
    id(texture_proiettile): "proiettile",
    id(texture_proiettile_pistola): "proiettile_pistola",
    id(texture_proiettile_scettro): "proiettile_scettro",
    id(texture_proiettile_balestra): "proiettile_balestra",
    id(texture_calamita): "calamita",
    id(texture_pozione): "pozione",
    id(texture_bacheca): "bacheca",
    id(texture_pc): "pc"
}

# Creazione dell'ombra del giocatore
ombra_giocatore = pygame.Surface((50, 18), pygame.SRCALPHA)
pygame.draw.ellipse(ombra_giocatore, (0, 0, 0, 100), (0, 0, 50, 18))

# Creazione delle ombre dei nemici
ombra_nemico = pygame.Surface((42, 14), pygame.SRCALPHA)
pygame.draw.ellipse(ombra_nemico, (0, 0, 0, 100), (0, 0, 42, 14))

# Creazione dell'ombra dei nemici ranged
ombra_nemico_ranged = pygame.Surface((42, 14), pygame.SRCALPHA)
pygame.draw.ellipse(ombra_nemico_ranged, (0, 0, 0, 100), (0, 0, 42, 14))

# Colori
nero = (0, 0, 0)
bianco = (255, 255, 255)

# Dimensione delle celle del mondo
tile_size = 64

# Dimensioni delle celle nella visuale isometrica
larghezza_tile_iso = 128
altezza_tile_iso = 64

# Fattori di conversione della prospettiva isometrica
fattore_iso_x = larghezza_tile_iso / 2
fattore_iso_y = altezza_tile_iso / 2

# Creazione della texture del pavimento isometrico
texture_pavimento_iso_base = pygame.Surface(
    (larghezza_tile_iso, altezza_tile_iso),
    pygame.SRCALPHA
)

# Recupero della texture originale
texture_pavimento_originale = texture_originali["pavimento"]

larghezza_originale = texture_pavimento_originale.get_width()
altezza_originale = texture_pavimento_originale.get_height()

# Trasformazione della texture quadrata in prospettiva isometrica
for y in range(altezza_tile_iso):
    for x in range(larghezza_tile_iso):

        # Coordinate relative al vertice superiore del rombo
        dx = (x - larghezza_tile_iso / 2) / (larghezza_tile_iso / 2)
        dy = y / (altezza_tile_iso / 2)

        # Conversione dalle coordinate isometriche
        # alle coordinate della texture originale
        u = (dy + dx) / 2
        v = (dy - dx) / 2

        # Controllo dei limiti del rombo
        if 0 <= u < 1 and 0 <= v < 1:

            # Recupero del pixel originale
            originale_x = int(u * larghezza_originale)
            originale_y = int(v * altezza_originale)

            colore = texture_pavimento_originale.get_at(
                (originale_x, originale_y)
            )

            # Posizionamento del pixel nella texture isometrica
            texture_pavimento_iso_base.set_at(
                (x, y),
                colore
            )

# Cache delle texture isometriche ridimensionate
cache_pavimento_iso = {}


# Funzione per ottenere la texture isometrica del pavimento
def ottieni_texture_pavimento_iso(larghezza, altezza):

    # Identificativo della dimensione richiesta
    chiave = (larghezza, altezza)

    # Controllo della cache
    if chiave not in cache_pavimento_iso:

        # Estensione dei bordi per chiudere le giunzioni
        margine = 3

        texture = pygame.Surface(
            (larghezza + margine * 2, altezza + margine * 2),
            pygame.SRCALPHA
        )

        # Estensione dei bordi del rombo
        estensione = margine / altezza

        for y in range(texture.get_height()):
            for x in range(texture.get_width()):

                # Coordinate rispetto al centro del rombo
                dx = (
                    x + 0.5 - texture.get_width() / 2
                ) / (larghezza / 2)

                dy = (
                    y + 0.5 - texture.get_height() / 2
                ) / (altezza / 2) + 1

                # Conversione nelle coordinate originali
                u = (dy + dx) / 2
                v = (dy - dx) / 2

                # Inclusione dei pixel lungo i bordi
                if (
                    -estensione <= u <= 1 + estensione
                    and -estensione <= v <= 1 + estensione
                ):

                    # Ripetizione dei pixel del bordo
                    originale_x = max(
                        0,
                        min(larghezza_originale - 1,
                            int(u * larghezza_originale))
                    )

                    originale_y = max(
                        0,
                        min(altezza_originale - 1,
                            int(v * altezza_originale))
                    )

                    colore = texture_pavimento_originale.get_at(
                        (originale_x, originale_y)
                    )

                    texture.set_at((x, y), colore)

        # Memorizzazione della texture
        cache_pavimento_iso[chiave] = texture

    return cache_pavimento_iso[chiave]


# Conversione delle coordinate del mondo in coordinate isometriche
def converti_coordinate_isometriche(x, y):

    # Conversione dell'asse orizzontale
    x_iso = (x - y) * fattore_iso_x / tile_size

    # Conversione dell'asse verticale
    y_iso = (x + y) * fattore_iso_y / tile_size

    return x_iso, y_iso


# Conversione delle coordinate del mondo in coordinate sullo schermo
def converti_coordinate_schermo(x, y, camera_x, camera_y):

    # Conversione della posizione dell'elemento
    x_iso, y_iso = converti_coordinate_isometriche(x, y)

    # Conversione della posizione della telecamera
    camera_iso_x, camera_iso_y = converti_coordinate_isometriche(
        camera_x,
        camera_y
    )

    # Posizionamento rispetto al centro della superficie
    posizione_x = larghezza_mondo // 2 + x_iso - camera_iso_x
    posizione_y = altezza_mondo // 2 + y_iso - camera_iso_y

    # Restituzione delle coordinate senza arrotondamento
    return posizione_x, posizione_y

# Conversione delle coordinate alla risoluzione effettiva
def converti_coordinate_schermo_effettive(x, y, camera_x, camera_y):

    # Conversione isometrica
    posizione_x, posizione_y = converti_coordinate_schermo(
        x,
        y,
        camera_x,
        camera_y
    )

    # Applicazione della scala del mondo
    posizione_x = round(posizione_x * scala_mondo)
    posizione_y = round(posizione_y * scala_mondo)

    return posizione_x, posizione_y

# Dimensioni dell'hub
colonne_hub = 20
righe_hub = 15

# Creazione della mappa dell'hub
mappa_hub = []

for riga in range(righe_hub):

    nuova_riga = []

    for colonna in range(colonne_hub):

        # Creazione dei alberi lungo il perimetro
        if (riga == 0 or riga == righe_hub - 1
            or colonna == 0 or colonna == colonne_hub - 1):

            nuova_riga.append(1)

        else:
            nuova_riga.append(0)

    mappa_hub.append(nuova_riga)

# Creazione dei alberi dell'hub
alberi_hub = []

for riga in range(righe_hub):
    for colonna in range(colonne_hub):

        if mappa_hub[riga][colonna] == 1:

            x = colonna * tile_size
            y = riga * tile_size

            # Creazione della hitbox identica a quella degli alberi
            albero = pygame.Rect(0, 0, 48, 32)
            albero.midbottom = (
                x + tile_size // 2,
                y + tile_size // 2
            )

            alberi_hub.append(albero)

# Collisioni continue invisibili del perimetro dell'hub
collisioni_perimetro_hub = [

    # Parete superiore
    pygame.Rect(0, 0, colonne_hub * tile_size, tile_size),

    # Parete inferiore
    pygame.Rect(
        0,
        (righe_hub - 1) * tile_size,
        colonne_hub * tile_size,
        tile_size
    ),

    # Parete sinistra
    pygame.Rect(
        0,
        tile_size,
        tile_size,
        (righe_hub - 2) * tile_size
    ),

    # Parete destra
    pygame.Rect(
        (colonne_hub - 1) * tile_size,
        tile_size,
        tile_size,
        (righe_hub - 2) * tile_size
    )
]

# Creazione del portale dell'hub
portale_hub = pygame.Rect(592, 432, 96, 96)

# Creazione della cassa dell'hub
cassa_hub = pygame.Rect(256, 576, 30, 20)

# Creazione della bacheca dell'hub
bacheca_hub = pygame.Rect(160, 576, 30, 20)

# Creazione del computer dell'hub
pc_hub = pygame.Rect(384, 576, 30, 20)

# Dimensioni dei chunk
dimensione_chunk = 10
dimensione_chunk_pixel = dimensione_chunk * tile_size

# Chunk generati
chunk_generati = {}

# alberi già generati
alberi_chunk_cache = {}

# Oggetti ambientali dei chunk
oggetti_chunk = {}

# Probabilità di generazione dei alberi
probabilita_alberi = 0.05

# Seed casuale della partita
seme_partita = random.randrange(0, 2**32)

# Area libera intorno all'ingresso del dungeon
posizione_iniziale = portale_hub.inflate(128, 128)

# Funzione per generare un chunk
def genera_chunk(chunk_x, chunk_y):

    # Creazione del chunk
    chunk = []

    # Generatore casuale basato sulle coordinate del chunk
    seme = seme_partita ^ (chunk_x * 73856093) ^ (chunk_y * 19349663)
    generatore = random.Random(seme)

    # Generazione delle righe
    for riga in range(dimensione_chunk):

        nuova_riga = []

        # Generazione delle colonne
        for colonna in range(dimensione_chunk):

            # Coordinate del tile nel mondo
            x = chunk_x * dimensione_chunk_pixel + colonna * tile_size
            y = chunk_y * dimensione_chunk_pixel + riga * tile_size

            # Creazione del rettangolo del tile
            albero = pygame.Rect(x, y, tile_size, tile_size)

            # Controllo dei alberi vicini
            albero_vicino = False

            # Controllo delle caselle circostanti
            for riga_vicina in range(max(0, riga - 1), min(dimensione_chunk, riga + 2)):
                for colonna_vicina in range(max(0, colonna - 1), min(dimensione_chunk, colonna + 2)):

                    # Controllo delle caselle già generate
                    if riga_vicina < riga:
                        if chunk[riga_vicina][colonna_vicina] == 1:
                            albero_vicino = True

                    elif riga_vicina == riga and colonna_vicina < colonna:
                        if nuova_riga[colonna_vicina] == 1:
                            albero_vicino = True

            # Generazione del albero
            if (generatore.random() < probabilita_alberi
                and not albero.inflate(64, 64).colliderect(posizione_iniziale)
                and not albero_vicino
                and riga > 0 and riga < dimensione_chunk - 1
                and colonna > 0 and colonna < dimensione_chunk - 1):

                nuova_riga.append(1)
            else:
                nuova_riga.append(0)

        chunk.append(nuova_riga)

    return chunk


# Funzione per generare gli oggetti di un chunk
def genera_oggetti_chunk(chunk_x, chunk_y, chunk):

    # Liste degli oggetti
    statue = []
    fontane = []
    librerie = []

    # Generatore casuale degli oggetti del chunk
    seme = seme_partita ^ (chunk_x * 73856093) ^ (chunk_y * 19349663) ^ 1
    generatore = random.Random(seme)

    # Probabilità di generazione degli oggetti
    probabilita_statua = 0.01
    probabilita_fontana = 0.01
    probabilita_libreria = 0.01

    # Numero di tentativi indipendenti dalla griglia
    numero_tentativi = (dimensione_chunk - 2) ** 2

    # Coordinate iniziali del chunk
    origine_x = chunk_x * dimensione_chunk_pixel
    origine_y = chunk_y * dimensione_chunk_pixel

    # Generazione casuale degli oggetti
    for _ in range(numero_tentativi):

        # Posizione casuale all'interno del chunk
        x = generatore.randint(
            origine_x + tile_size * 2,
            origine_x + dimensione_chunk_pixel - tile_size * 2
        )

        y = generatore.randint(
            origine_y + tile_size * 2,
            origine_y + dimensione_chunk_pixel - tile_size * 2
        )

        # Estrazione casuale del tipo di oggetto
        estrazione = generatore.random()

        if estrazione < probabilita_statua:
            destinazione = statue
            dimensione_spazio = 64

        elif estrazione < probabilita_statua + probabilita_fontana:
            destinazione = fontane
            dimensione_spazio = 96

        elif estrazione < probabilita_statua + probabilita_fontana + probabilita_libreria:
            destinazione = librerie
            dimensione_spazio = 64

        else:
            continue

        # Selezione della texture dell'oggetto
        if destinazione is statue:
            texture_oggetto = texture_statua

        elif destinazione is fontane:
            texture_oggetto = texture_fontana

        else:
            texture_oggetto = texture_libreria

        # Calcolo delle dimensioni della hitbox
        larghezza_hitbox, profondita_hitbox = calcola_dimensioni_hitbox(
            texture_oggetto
        )

        # Creazione della hitbox ancorata alla base dell'oggetto
        oggetto = pygame.Rect(
            0,
            0,
            larghezza_hitbox,
            profondita_hitbox
        )

        oggetto.midbottom = (x, y)

        # Creazione dello spazio di sicurezza
        spazio = pygame.Rect(0, 0, dimensione_spazio, dimensione_spazio)
        spazio.center = (x, y)
        spazio.inflate_ip(32, 32)

        # Controllo della distanza dagli altri oggetti
        if (
            not any(
                spazio.colliderect(obj.inflate(64, 64))
                for obj in statue + fontane + librerie
            )
            and not spazio.colliderect(posizione_iniziale)
        ):
            destinazione.append(oggetto)

    # Restituzione degli oggetti generati
    return statue, fontane, librerie

# Calcolo della hitbox dalla base visibile della texture
def calcola_dimensioni_hitbox(texture):

    # Rettangolo contenente soltanto i pixel visibili
    area_visibile = texture.get_bounding_rect(min_alpha=127)

    # Consideriamo il 20% inferiore dell'oggetto
    altezza_base = max(1, round(area_visibile.height * 0.20))

    area_base = pygame.Rect(
        area_visibile.left,
        area_visibile.bottom - altezza_base,
        area_visibile.width,
        altezza_base
    )

    # Recupero dei pixel visibili nella parte inferiore
    base_visibile = texture.subsurface(area_base).get_bounding_rect(
        min_alpha=127
    )

    # Conversione approssimativa dalla larghezza isometrica
    # alle dimensioni della hitbox nel mondo
    larghezza = max(1, round(base_visibile.width / 2))
    profondita = max(1, round(larghezza * 0.65))

    return larghezza, profondita

# Funzione per ottenere un chunk
def ottieni_chunk(chunk_x, chunk_y):

    # Coordinate del chunk
    coordinate = (chunk_x, chunk_y)

    # Controllo se il chunk è già stato generato
    if coordinate not in chunk_generati:

        # Generazione del chunk
        chunk_generati[coordinate] = genera_chunk(chunk_x, chunk_y)

        # Generazione degli oggetti ambientali
        oggetti_chunk[coordinate] = genera_oggetti_chunk(
            chunk_x,
            chunk_y,
            chunk_generati[coordinate]
        )

    # Restituzione del chunk
    return chunk_generati[coordinate]

# Funzione per ottenere i alberi di un chunk
def ottieni_alberi_chunk(chunk_x, chunk_y):

    # Coordinate del chunk
    coordinate = (chunk_x, chunk_y)

    # Controllo se i alberi sono già stati generati
    if coordinate not in alberi_chunk_cache:

        # Recupero del chunk
        chunk = ottieni_chunk(chunk_x, chunk_y)

        # Recupero degli oggetti ambientali
        statue, fontane, librerie = oggetti_chunk[coordinate]

        # Lista delle collisioni degli alberi
        alberi = []

        # Conteggio degli alberi originariamente generati
        numero_alberi = sum(
            riga.count(1)
            for riga in chunk
        )

        # Generatore casuale degli alberi
        seme = seme_partita ^ (chunk_x * 73856093) ^ (chunk_y * 19349663) ^ 2
        generatore = random.Random(seme)

        # Coordinate iniziali del chunk
        origine_x = chunk_x * dimensione_chunk_pixel
        origine_y = chunk_y * dimensione_chunk_pixel

        # Generazione degli alberi in posizioni indipendenti
        for _ in range(numero_alberi):

            # Ricerca di una posizione libera
            for tentativo in range(200):

                # Posizione casuale all'interno del chunk
                x = generatore.randint(
                    origine_x + tile_size * 2,
                    origine_x + dimensione_chunk_pixel - tile_size * 2
                )

                y = generatore.randint(
                    origine_y + tile_size * 2,
                    origine_y + dimensione_chunk_pixel - tile_size * 2
                )

                # Creazione della hitbox ancorata alla base dell'albero
                albero = pygame.Rect(0, 0, 48, 32)
                albero.midbottom = (x, y)

                # Spazio di sicurezza dell'albero
                spazio = pygame.Rect(0, 0, 80, 80)
                spazio.center = (x, y)

                # Controllo della distanza dagli altri alberi e oggetti
                if (
                    not spazio.colliderect(posizione_iniziale)
                    and not any(
                        spazio.colliderect(albero)
                        for albero in alberi
                    )
                    and not any(
                        spazio.colliderect(obj.inflate(64, 64))
                        for obj in statue + fontane + librerie
                    )
                ):

                    alberi.append(albero)
                    break

        # Salvataggio degli alberi generati
        alberi_chunk_cache[coordinate] = alberi

    # Restituzione delle hitbox degli alberi
    return alberi_chunk_cache[coordinate]

# Funzione per controllare se il giocatore si trova nell'area di attacco
def giocatore_nell_area_attacco(nemico, direzione):

    # Vettore dal nemico al giocatore
    direzione_giocatore = pygame.Vector2(
        giocatore.centerx - nemico.centerx,
        giocatore.centery - nemico.centery
    )

    # Controllo della distanza
    distanza = direzione_giocatore.length()

    if distanza > raggio_attacco_nemico:
        return False

    # Controllo che la direzione sia valida
    if distanza == 0:
        return True

    # Normalizzazione della direzione
    direzione_giocatore = direzione_giocatore.normalize()

    # Calcolo dell'angolo tra attacco e giocatore
    prodotto = direzione.dot(direzione_giocatore)

    prodotto = max(-1, min(1, prodotto))

    angolo = math.acos(prodotto)

    # Controllo dell'ampiezza dell'attacco
    return angolo <= ampiezza_attacco_nemico / 2

# Funzione per disegnare un settore convertito in prospettiva isometrica
def disegna_settore_isometrico(
    punto_centro,
    direzione,
    ampiezza,
    portata,
    camera_x,
    camera_y,
    colore,
    colore_bordo,
    spessore=2
):

    # Calcolo dell'angolo della direzione nel mondo
    angolo_centrale = math.atan2(
        direzione.y,
        direzione.x
    )

    # Conversione del centro in coordinate isometriche
    centro = converti_coordinate_schermo(
        punto_centro[0],
        punto_centro[1],
        camera_x,
        camera_y
    )

    # Primo punto del settore
    punti = [centro]

    # Calcolo dei punti dell'arco
    for i in range(33):

        # Angolo del punto attuale
        angolo = (
            angolo_centrale
            - ampiezza / 2
            + ampiezza * i / 32
        )

        # Posizione del punto nel mondo
        punto_x = punto_centro[0] + math.cos(angolo) * portata
        punto_y = punto_centro[1] + math.sin(angolo) * portata

        # Conversione del punto in coordinate isometriche
        punto_schermo = converti_coordinate_schermo(
            punto_x,
            punto_y,
            camera_x,
            camera_y
        )

        punti.append(punto_schermo)

    # Calcolo dei limiti del settore
    sinistra = min(punto[0] for punto in punti)
    destra = max(punto[0] for punto in punti)
    alto = min(punto[1] for punto in punti)
    basso = max(punto[1] for punto in punti)

    # Creazione del rettangolo con un piccolo margine
    rettangolo = pygame.Rect(
        sinistra,
        alto,
        max(1, destra - sinistra),
        max(1, basso - alto)
    ).inflate(spessore * 2, spessore * 2)

    # Creazione della superficie trasparente
    superficie = pygame.Surface(
        rettangolo.size,
        pygame.SRCALPHA
    )

    # Conversione dei punti in coordinate locali
    punti_locali = [
        (
            punto[0] - rettangolo.left,
            punto[1] - rettangolo.top
        )
        for punto in punti
    ]

    # Disegno del settore semitrasparente
    pygame.draw.polygon(
        superficie,
        colore,
        punti_locali
    )

    # Disegno del bordo curvo
    pygame.draw.lines(
        superficie,
        colore_bordo,
        False,
        punti_locali[1:],
        spessore
    )

    # Disegno dei due lati del settore
    pygame.draw.line(
        superficie,
        colore_bordo,
        punti_locali[0],
        punti_locali[1],
        spessore
    )

    pygame.draw.line(
        superficie,
        colore_bordo,
        punti_locali[0],
        punti_locali[-1],
        spessore
    )

    # Disegno del settore sul mondo
    schermo.blit(
        superficie,
        rettangolo.topleft
    )


# Funzione per disegnare l'indicatore dell'attacco melee
def disegna_indicatore_attacco(nemico, direzione, camera_x, camera_y):

    # Disegno del settore di attacco
    disegna_settore_isometrico(
        (nemico.centerx, nemico.centery),
        direzione,
        ampiezza_attacco_nemico,
        raggio_attacco_nemico,
        camera_x,
        camera_y,
        (230, 35, 35, 85),
        (255, 65, 65, 190)
    )


# Funzione per disegnare l'indicatore dell'attacco ranged
def disegna_indicatore_attacco_ranged(nemico, direzione, camera_x, camera_y):

    # Punto iniziale della traiettoria nel mondo
    inizio_mondo = pygame.Vector2(
        nemico.centerx,
        nemico.centery
    )

    # Punto finale della traiettoria nel mondo
    fine_mondo = (
        inizio_mondo
        + direzione * portata_proiettile_ranged
    )

    # Conversione del punto iniziale
    inizio = pygame.Vector2(
        converti_coordinate_schermo(
            inizio_mondo.x,
            inizio_mondo.y,
            camera_x,
            camera_y
        )
    )

    # Conversione del punto finale
    fine = pygame.Vector2(
        converti_coordinate_schermo(
            fine_mondo.x,
            fine_mondo.y,
            camera_x,
            camera_y
        )
    )

    # Creazione del rettangolo che contiene la linea
    sinistra = round(min(inizio.x, fine.x))
    alto = round(min(inizio.y, fine.y))
    destra = round(max(inizio.x, fine.x))
    basso = round(max(inizio.y, fine.y))

    rettangolo = pygame.Rect(
        sinistra,
        alto,
        destra - sinistra,
        basso - alto
    )

    # Margine intorno alla linea
    rettangolo.inflate_ip(12, 12)

    # Creazione della superficie trasparente
    superficie = pygame.Surface(
        rettangolo.size,
        pygame.SRCALPHA
    )

    # Coordinate locali della linea
    inizio_locale = (
        round(inizio.x - rettangolo.left),
        round(inizio.y - rettangolo.top)
    )

    fine_locale = (
        round(fine.x - rettangolo.left),
        round(fine.y - rettangolo.top)
    )

    # Disegno della zona rossa semitrasparente
    pygame.draw.line(
        superficie,
        (230, 35, 35, 70),
        inizio_locale,
        fine_locale,
        10
    )

    # Disegno della linea rossa centrale
    pygame.draw.line(
        superficie,
        (255, 65, 65, 190),
        inizio_locale,
        fine_locale,
        2
    )

    # Disegno dell'indicatore
    schermo.blit(
        superficie,
        rettangolo.topleft
    )


    # Punto iniziale della traiettoria sullo schermo
    inizio = pygame.Vector2(
        nemico.centerx - camera_x,
        nemico.centery - camera_y
    )

    # Punto finale della traiettoria
    fine = inizio + direzione * portata_proiettile_ranged

    # Creazione del rettangolo che contiene la linea
    sinistra = round(min(inizio.x, fine.x))
    alto = round(min(inizio.y, fine.y))
    destra = round(max(inizio.x, fine.x))
    basso = round(max(inizio.y, fine.y))

    rettangolo = pygame.Rect(
        sinistra,
        alto,
        destra - sinistra,
        basso - alto
    )

    # Margine intorno alla linea
    rettangolo.inflate_ip(12, 12)

    # Creazione della superficie trasparente
    superficie = pygame.Surface(
        rettangolo.size,
        pygame.SRCALPHA
    )

    # Coordinate locali della linea
    inizio_locale = (
        round(inizio.x - rettangolo.left),
        round(inizio.y - rettangolo.top)
    )

    fine_locale = (
        round(fine.x - rettangolo.left),
        round(fine.y - rettangolo.top)
    )

    # Disegno della zona rossa semitrasparente
    pygame.draw.line(
        superficie,
        (230, 35, 35, 70),
        inizio_locale,
        fine_locale,
        10
    )

    # Disegno della linea rossa centrale
    pygame.draw.line(
        superficie,
        (255, 65, 65, 190),
        inizio_locale,
        fine_locale,
        2
    )

    # Disegno dell'indicatore
    schermo.blit(
        superficie,
        rettangolo.topleft
    )

# Funzione per infliggere danno al giocatore
def subisci_danno(danno):

    global salute_giocatore, tempo_invulnerabilita, gioco_terminato

    # Controllo dell'invulnerabilità
    if tempo_invulnerabilita > 0:
        return

    # Riduzione della salute
    salute_giocatore -= danno

    # Attivazione dell'invulnerabilità
    tempo_invulnerabilita = durata_invulnerabilita

    # Impedisce alla salute di scendere sotto zero
    if salute_giocatore < 0:
        salute_giocatore = 0

    # Controllo della morte del giocatore
    if salute_giocatore == 0:

        # Riproduzione del suono della morte
        riproduci_effetto("morte_giocatore")

        # Riproduzione del suono della schermata di game over
        riproduci_effetto("game_over_interfaccia")

        # Achievement per la prima morte
        sblocca_achievement("benvenuto_all_inferno")

        # Achievement per la morte entro il primo minuto
        if tempo_run <= 60:
            sblocca_achievement("non_era_giornata")

        gioco_terminato = True

    else:

        # Riproduzione del suono del danno
        riproduci_effetto("danno_giocatore")


# Funzione per trovare il nemico più vicino
def trova_nemico_piu_vicino(portata):

    # Unione di tutte le liste dei nemici
    tutti_nemici = (
        nemici
        + nemici_ranged
        + miniboss1
        + miniboss2
        + boss
    )

    # Nessun bersaglio trovato inizialmente
    nemico_piu_vicino = None
    distanza_minima = portata

    # Controllo di tutti i nemici
    for nemico in tutti_nemici:

        # Calcolo della distanza tra i centri
        distanza = math.dist(
            giocatore.center,
            nemico.center
        )

        # Aggiornamento del bersaglio più vicino
        if distanza <= distanza_minima:
            distanza_minima = distanza
            nemico_piu_vicino = nemico

    # Restituzione del bersaglio
    return nemico_piu_vicino

# Funzione per controllare se un nemico si trova nell'area di un attacco melee
def nemico_nell_area_coltello(
    nemico,
    direzione,
    portata=None,
    ampiezza=None
):

    # Utilizzo dei parametri del coltello se non specificati
    if portata is None:
        portata = portata_coltello

    if ampiezza is None:
        ampiezza = ampiezza_attacco_coltello

    # Vettore dal giocatore al nemico
    direzione_nemico = pygame.Vector2(
        nemico.centerx - giocatore.centerx,
        nemico.centery - giocatore.centery
    )

    # Distanza dal giocatore
    distanza = direzione_nemico.length()

    # Controllo della gittata
    if distanza > portata:
        return False

    # Il nemico si trova esattamente sul giocatore
    if distanza == 0:
        return True

    # Normalizzazione della direzione
    direzione_nemico = direzione_nemico.normalize()

    # Calcolo dell'angolo tra attacco e nemico
    prodotto = direzione.dot(direzione_nemico)

    prodotto = max(-1, min(1, prodotto))

    angolo = math.acos(prodotto)

    # Controllo che il nemico sia dentro il settore
    return angolo <= ampiezza / 2

# Funzione per controllare l'area di attacco della katana
def nemico_nell_area_katana(nemico, direzione, portata, ampiezza):

    # Vettore dal giocatore al nemico
    direzione_nemico = pygame.Vector2(
        nemico.centerx - giocatore.centerx,
        nemico.centery - giocatore.centery
    )

    # Controllo della distanza
    distanza = direzione_nemico.length()

    if distanza > portata:
        return False

    if distanza == 0:
        return True

    # Calcolo dell'angolo
    direzione_nemico = direzione_nemico.normalize()
    prodotto = direzione.dot(direzione_nemico)
    prodotto = max(-1, min(1, prodotto))
    angolo = math.acos(prodotto)

    return angolo <= ampiezza / 2


# Funzione per controllare l'area di attacco della kusarigama
def nemico_nell_area_kusarigama(nemico, direzione, portata, ampiezza):

    # Vettore dal giocatore al nemico
    direzione_nemico = pygame.Vector2(
        nemico.centerx - giocatore.centerx,
        nemico.centery - giocatore.centery
    )

    # Controllo della distanza
    distanza = direzione_nemico.length()

    if distanza > portata:
        return False

    if distanza == 0:
        return True

    # Calcolo dell'angolo
    direzione_nemico = direzione_nemico.normalize()
    prodotto = direzione.dot(direzione_nemico)
    prodotto = max(-1, min(1, prodotto))
    angolo = math.acos(prodotto)

    return angolo <= ampiezza / 2

# Funzione per creare una sfera di esperienza
def crea_sfera_exp(nemico, quantita):

    # Applicazione del bonus alla quantità di EXP
    quantita = round(
        quantita * (1 + bonus_carte["quantita_exp"] / 100)
    )

    # Scelta della texture in base alla quantità di esperienza
    if quantita >= 50:
        texture = texture_exp_grande

    elif quantita >= 20:
        texture = texture_exp_media

    else:
        texture = texture_exp

    # Piccolo spostamento casuale dalla posizione del nemico
    spostamento_x = random.randint(-12, 12)
    spostamento_y = random.randint(-12, 12)

    # Creazione della sfera nella posizione del nemico
    sfere_exp.append({
        "posizione": pygame.Vector2(
            nemico.centerx + spostamento_x,
            nemico.centery + spostamento_y
        ),
        "quantita": quantita,
        "texture": texture
    })

# Funzione per generare il drop della calamita
def crea_drop_calamita(nemico):

    # Probabilità di drop dell'1%
    if random.random() < 0.01:

        # Piccolo spostamento casuale
        spostamento_x = random.randint(-12, 12)
        spostamento_y = random.randint(-12, 12)

        # Creazione della calamita
        calamite.append({
            "posizione": pygame.Vector2(
                nemico.centerx + spostamento_x,
                nemico.centery + spostamento_y
            )
        })


# Funzione per generare il drop della pozione
def crea_drop_pozione(nemico):

    # Probabilità di drop dell'1%
    if random.random() < 0.01:

        # Piccolo spostamento casuale
        spostamento_x = random.randint(-12, 12)
        spostamento_y = random.randint(-12, 12)

        # Creazione della pozione
        pozioni.append({
            "posizione": pygame.Vector2(
                nemico.centerx + spostamento_x,
                nemico.centery + spostamento_y
            )
        })

# Funzione per infliggere danno a un nemico
def infliggi_danno_nemico(nemico, danno):

    # Permette di modificare la salute del giocatore
    global salute_giocatore
    global uccisioni_totali, uccisioni_speciali, uccisioni_run
    global miniboss1_sconfitto_run, miniboss2_sconfitto_run
    global gioco_terminato, gioco_vinto

    # Controllo della probabilità di colpo critico
    colpo_critico = False

    if random.random() * 100 < probabilita_critico:

        # Il colpo è critico
        colpo_critico = True

        # Raddoppio del danno
        danno *= 2

    # Applicazione del bonus contro boss e miniboss
    if nemico in miniboss1 or nemico in miniboss2 or nemico in boss:

        danno = round(
            danno * (1 + bonus_carte["danno_boss"] / 100)
        )

    # Identificativo del nemico
    identificativo = id(nemico)

    # Controllo che il nemico sia ancora presente e attivo
    if nemico in nemici or nemico in nemici_ranged:

        # Il nemico è già stato eliminato
        if identificativo not in salute_nemici:
            return

    elif (
        nemico in miniboss1
        or nemico in miniboss2
        or nemico in boss
    ):

        # Il nemico speciale è già stato eliminato
        if identificativo not in salute_nemici_speciali:
            return

    else:

        # Il nemico non esiste più
        return

    # Calcolo della salute attuale del nemico
    if nemico in nemici or nemico in nemici_ranged:
        salute_rimanente = salute_nemici[identificativo]
    else:
        salute_rimanente = salute_nemici_speciali[identificativo]

    # Calcolo dei danni effettivamente inflitti
    danno_effettivo = min(danno, salute_rimanente)

    # Creazione del numero del danno
    if mostra_numeri_danno:
        numeri_danno.append({
            "posizione": pygame.Vector2(
                nemico.centerx,
                nemico.top - 20
            ),
            "valore": round(danno_effettivo),
            "critico": colpo_critico,
            "timer": 0.8
        })

    # Recupero della salute tramite Lifesteal
    salute_giocatore += (
        danno_effettivo * bonus_carte["lifesteal"] / 100
    )

    # Rispetto degli HP massimi
    salute_giocatore = min(
        salute_giocatore,
        salute_massima
    )

    # Controllo dei nemici normali e ranged
    if nemico in nemici or nemico in nemici_ranged:

        # Riduzione della salute
        salute_nemici[identificativo] -= danno

        # Riproduzione del suono del danno
        riproduci_effetto("danno_nemico")

        # Controllo della morte
        if salute_nemici[identificativo] <= 0:

            # Riproduzione del suono della morte
            riproduci_effetto("morte_nemico")

            # Achievement per la prima eliminazione
            sblocca_achievement("primo_sangue")

            # Aggiornamento dei contatori delle eliminazioni
            uccisioni_totali = incrementa_statistica("uccisioni_totali")
            uccisioni_run += 1

            # Controllo degli achievement per le eliminazioni
            if uccisioni_totali >= 100:
                sblocca_achievement("sterminatore")

            if uccisioni_totali >= 1000:
                sblocca_achievement("carneficina")

            if uccisioni_totali >= 10000:
                sblocca_achievement("apocalisse")

            if uccisioni_run >= 500:
                sblocca_achievement("nemmeno_un_superstite")

            # Controllo del drop della calamita
            crea_drop_calamita(nemico)

            # Controllo del drop della pozione
            crea_drop_pozione(nemico)

            # Rimozione del nemico dalla lista corretta
            if nemico in nemici:

                # Probabilità di drop della sfera EXP media del 10%
                if random.random() < 0.10:
                    crea_sfera_exp(nemico, 20)

                else:
                    crea_sfera_exp(nemico, 10)

                # Rimozione dell'eventuale attacco in preparazione
                attacchi_in_preparazione_nemici.pop(id(nemico), None)
                nemici.remove(nemico)

            elif nemico in nemici_ranged:

                # Creazione della sfera di esperienza
                crea_sfera_exp(nemico, 12)

                # Rimozione dell'eventuale attacco in preparazione
                attacchi_ranged_in_preparazione.pop(id(nemico), None)

                # Rimozione del nemico
                nemici_ranged.remove(nemico)

            # Rimozione della salute
            del salute_nemici[identificativo]

            # Rimozione dei timer degli attacchi
            timer_attacchi_nemici.pop(identificativo, None)
            timer_attacchi_ranged.pop(identificativo, None)

    # Controllo dei miniboss e del boss
    else:

        # Riduzione della salute
        salute_nemici_speciali[identificativo] -= danno

        # Riproduzione del suono del danno
        if nemico in miniboss1:
            riproduci_effetto("danno_miniboss1")

        elif nemico in miniboss2:
            riproduci_effetto("danno_miniboss2")

        elif nemico in boss:
            riproduci_effetto("danno_boss")

        # Controllo della morte
        if salute_nemici_speciali[identificativo] <= 0:

            # Riproduzione del suono della morte
            if nemico in miniboss1:
                riproduci_effetto("morte_miniboss1")

            elif nemico in miniboss2:
                riproduci_effetto("morte_miniboss2")

            elif nemico in boss:
                riproduci_effetto("morte_boss")

            # Aggiornamento dei contatori delle eliminazioni
            uccisioni_totali = incrementa_statistica("uccisioni_totali")
            uccisioni_speciali = incrementa_statistica("uccisioni_speciali")
            uccisioni_run += 1

            # Controllo degli achievement per le eliminazioni
            if uccisioni_totali >= 100:
                sblocca_achievement("sterminatore")

            if uccisioni_totali >= 1000:
                sblocca_achievement("carneficina")

            if uccisioni_totali >= 10000:
                sblocca_achievement("apocalisse")

            if uccisioni_speciali >= 100:
                sblocca_achievement("cacciatore")

            if uccisioni_run >= 500:
                sblocca_achievement("nemmeno_un_superstite")

            # Controllo del drop della calamita
            crea_drop_calamita(nemico)

            # Controllo del drop della pozione
            crea_drop_pozione(nemico)

            # Rimozione dalla lista corretta
            if nemico in miniboss1:

                # Achievement per la sconfitta del primo miniboss
                sblocca_achievement("prima_grande_minaccia")

                # Registrazione della sconfitta nella run
                miniboss1_sconfitto_run = True

                # Controllo se entrambi i miniboss sono stati sconfitti
                if miniboss2_sconfitto_run:
                    sblocca_achievement("cacciatore_di_taglie")

                # Creazione della sfera di esperienza
                crea_sfera_exp(nemico, 50)

                miniboss1.remove(nemico)

            elif nemico in miniboss2:

                # Achievement per la prima sconfitta di un miniboss
                sblocca_achievement("prima_grande_minaccia")

                # Registrazione della sconfitta nella run
                miniboss2_sconfitto_run = True

                # Controllo se entrambi i miniboss sono stati sconfitti
                if miniboss1_sconfitto_run:
                    sblocca_achievement("cacciatore_di_taglie")

                # Creazione della sfera di esperienza
                crea_sfera_exp(nemico, 75)

                miniboss2.remove(nemico)

            elif nemico in boss:

                # Achievement per la sconfitta del boss finale
                sblocca_achievement("fine_dei_giochi")

                # Achievement per il completamento della prima run
                sblocca_achievement("sopravvissuto")

                # Achievement per una run completata senza morire
                sblocca_achievement("vittoria_perfetta")

                # Registrazione della vittoria
                gioco_vinto = True
                gioco_terminato = True

                # Creazione della sfera di esperienza
                crea_sfera_exp(nemico, 150)

                boss.remove(nemico)

            # Rimozione della salute
            del salute_nemici_speciali[identificativo]

# Funzione per generare un nemico
def genera_nemico():

    # Distanza minima e massima dal giocatore
    distanza_minima = 1250
    distanza_massima = 1750

    # Generazione della posizione
    angolo = random.uniform(0, math.pi * 2)
    distanza = random.randint(distanza_minima, distanza_massima)

    x = giocatore.centerx + math.cos(angolo) * distanza
    y = giocatore.centery + math.sin(angolo) * distanza

    # Creazione del nemico
    nemico = pygame.Rect(round(x), round(y), 30, 20)

    # Controllo degli ostacoli presenti nel dungeon
    ostacoli = alberi_chunk + statue_chunk + fontane_chunk + librerie_chunk

    # Creazione di un margine di sicurezza intorno al nemico
    spazio_nemico = nemico.inflate(20, 20)

    # Controllo dello spazio disponibile
    if any(spazio_nemico.colliderect(ostacolo) for ostacolo in ostacoli):
        return

    # Controllo della distanza dal giocatore
    if spazio_nemico.colliderect(giocatore.inflate(80, 80)):
        return

    # Aggiunta del nemico
    nemici.append(nemico)

    # Assegnazione della salute iniziale
    salute_nemici[id(nemico)] = salute_massima_nemico

# Generazione dei miniboss e del boss
def genera_nemico_speciale(lista_nemici, larghezza, altezza):
    distanza_minima = 1250
    distanza_massima = 1750

    angolo = random.uniform(0, math.pi * 2)
    distanza = random.randint(distanza_minima, distanza_massima)

    x = giocatore.centerx + math.cos(angolo) * distanza
    y = giocatore.centery + math.sin(angolo) * distanza

    nemico = pygame.Rect(round(x), round(y), larghezza, altezza)

    ostacoli = alberi_chunk + statue_chunk + fontane_chunk + librerie_chunk
    spazio_nemico = nemico.inflate(20, 20)

    if any(spazio_nemico.colliderect(ostacolo) for ostacolo in ostacoli):
        return False

    if spazio_nemico.colliderect(giocatore.inflate(80, 80)):
        return False

    lista_nemici.append(nemico)

    # Assegnazione della salute iniziale
    if lista_nemici is miniboss1:
        salute_nemici_speciali[id(nemico)] = salute_massima_miniboss1

    elif lista_nemici is miniboss2:
        salute_nemici_speciali[id(nemico)] = salute_massima_miniboss2

    elif lista_nemici is boss:
        salute_nemici_speciali[id(nemico)] = salute_massima_boss

    return True

# Funzione per generare un nemico ranged
def genera_nemico_ranged():

    # Distanza minima e massima dal giocatore
    distanza_minima = 1250
    distanza_massima = 1750

    # Generazione della posizione
    angolo = random.uniform(0, math.pi * 2)
    distanza = random.randint(distanza_minima, distanza_massima)

    x = giocatore.centerx + math.cos(angolo) * distanza
    y = giocatore.centery + math.sin(angolo) * distanza

    # Creazione del nemico
    nemico = pygame.Rect(round(x), round(y), 30, 20)

    # Controllo degli ostacoli presenti nel dungeon
    ostacoli = alberi_chunk + statue_chunk + fontane_chunk + librerie_chunk

    # Creazione di un margine di sicurezza intorno al nemico
    spazio_nemico = nemico.inflate(20, 20)

    # Controllo dello spazio disponibile
    if any(spazio_nemico.colliderect(ostacolo) for ostacolo in ostacoli):
        return

    # Controllo della distanza dal giocatore
    if spazio_nemico.colliderect(giocatore.inflate(80, 80)):
        return

    # Aggiunta del nemico ranged
    nemici_ranged.append(nemico)

    # Assegnazione della salute iniziale
    salute_nemici[id(nemico)] = salute_massima_nemico_ranged

# Funzione per creare il rettangolo grafico di un oggetto
def crea_rettangolo_grafico(punto_appoggio, texture, spostamento_x=0, spostamento_y=0):

    # Dimensioni della texture
    larghezza, altezza = texture.get_size()

    # Creazione del rettangolo grafico
    rettangolo = pygame.Rect(
        punto_appoggio[0] - larghezza // 2 + spostamento_x,
        punto_appoggio[1] - altezza + spostamento_y,
        larghezza,
        altezza
    )

    return rettangolo

# Funzione per scegliere una direzione che aggira gli ostacoli
def scegli_direzione_nemico(nemico, direzione, ostacoli):

    # Controllo della direzione
    if direzione.length_squared() == 0:
        return pygame.Vector2(0, 0)

    # Distanza utilizzata per verificare la presenza di ostacoli
    distanza_controllo = 60

    # Direzioni alternative da provare
    angoli = [0, 30, -30, 60, -60, 90, -90, 120, -120, 150, -150, 180]

    direzione_migliore = pygame.Vector2(0, 0)
    punteggio_migliore = -1

    # Controllo delle direzioni alternative
    for angolo in angoli:

        direzione_prova = direzione.rotate(angolo)

        # Controllo del percorso a piccoli intervalli
        passi_controllo = 6
        passi_liberi = 0

        for passo in range(1, passi_controllo + 1):

            distanza = distanza_controllo * passo / passi_controllo

            rettangolo_prova = nemico.move(
                round(direzione_prova.x * distanza),
                round(direzione_prova.y * distanza)
            )

            # Controllo collisioni
            if any(
                rettangolo_prova.colliderect(ostacolo)
                for ostacolo in ostacoli
            ):
                break

            passi_liberi += 1

        # Scarto delle direzioni completamente bloccate
        if passi_liberi == 0:
            continue

        # Valutazione della direzione
        punteggio = (
            passi_liberi * 10
            + direzione_prova.dot(direzione)
        )

        if punteggio > punteggio_migliore:
            punteggio_migliore = punteggio
            direzione_migliore = direzione_prova

    # Restituzione della direzione scelta
    return direzione_migliore


# Movimento dei miniboss e del boss
def muovi_nemici_speciali(dt):

    # Unione delle liste dei nemici speciali
    tutti_nemici_speciali = miniboss1 + miniboss2 + boss

    # Movimento di ogni nemico speciale
    for nemico in tutti_nemici_speciali:

        # Ostacoli che i nemici speciali non possono attraversare
        ostacoli_nemici = (
            alberi_chunk + statue_chunk + fontane_chunk + librerie_chunk
            + [giocatore] + nemici + nemici_ranged
        )

        # Aggiunta degli altri nemici speciali agli ostacoli
        ostacoli_nemici += [
            altro for altro in tutti_nemici_speciali if altro is not nemico
        ]

        # Direzione verso il giocatore
        direzione = pygame.Vector2(
            giocatore.centerx - nemico.centerx,
            giocatore.centery - nemico.centery
        )

        # Normalizzazione della direzione
        if direzione.length() > 0:
            direzione = direzione.normalize()

        # Scelta della direzione per aggirare gli ostacoli
        direzione = scegli_direzione_nemico(
            nemico,
            direzione,
            ostacoli_nemici
        )

        # Calcolo dello spostamento
        spostamento_nemico = direzione * velocita_nemico_attuale * dt

        # Movimento orizzontale
        nemico.x += round(spostamento_nemico.x)

        for ostacolo in ostacoli_nemici:
            if nemico.colliderect(ostacolo):
                nemico.x -= round(spostamento_nemico.x)
                break

        # Movimento verticale
        nemico.y += round(spostamento_nemico.y)

        for ostacolo in ostacoli_nemici:
            if nemico.colliderect(ostacolo):
                nemico.y -= round(spostamento_nemico.y)
                break


# Disegno della barra della salute dei nemici normali
def disegna_barra_salute_nemico_normale(nemico, salute, salute_massima, camera_x, camera_y):

    # Dimensioni della barra
    larghezza_barra = 32
    altezza_barra = 4

    # Calcolo della percentuale di salute
    percentuale_salute = salute / salute_massima
    percentuale_salute = max(0, min(percentuale_salute, 1))

    # Punto di appoggio inferiore del nemico
    punto_x = nemico.centerx
    punto_y = nemico.bottom

    # Conversione delle coordinate in prospettiva isometrica
    x, y = converti_coordinate_schermo(
        punto_x,
        punto_y,
        camera_x,
        camera_y
    )

    # Posizionamento della barra sopra la texture
    y -= 55

    # Centratura della barra
    x -= larghezza_barra // 2

    # Sfondo della barra
    pygame.draw.rect(
        schermo,
        (60, 0, 0),
        (x, y, larghezza_barra, altezza_barra)
    )

    # Parte della barra che rappresenta la salute
    pygame.draw.rect(
        schermo,
        (220, 40, 40),
        (
            x,
            y,
            round(larghezza_barra * percentuale_salute),
            altezza_barra
        )
    )


# Disegno della barra della salute di un nemico speciale
def disegna_barra_salute_nemico(
    nemico,
    salute,
    salute_massima,
    camera_x,
    camera_y,
    altezza_texture=75
):

    # Dimensioni della barra
    larghezza_barra = 50
    altezza_barra = 6

    # Calcolo della percentuale di salute
    percentuale_salute = salute / salute_massima
    percentuale_salute = max(0, min(percentuale_salute, 1))

    # Punto di appoggio inferiore del nemico
    punto_x = nemico.centerx
    punto_y = nemico.bottom

    # Conversione delle coordinate in prospettiva isometrica
    x, y = converti_coordinate_schermo(
        punto_x,
        punto_y,
        camera_x,
        camera_y
    )

    # Posizionamento della barra sopra la texture
    y -= altezza_texture + 8

    # Centratura della barra
    x -= larghezza_barra // 2

    # Sfondo della barra
    pygame.draw.rect(
        schermo,
        (60, 0, 0),
        (x, y, larghezza_barra, altezza_barra)
    )

    # Parte della barra che rappresenta la salute
    pygame.draw.rect(
        schermo,
        (220, 40, 40),
        (
            x,
            y,
            round(larghezza_barra * percentuale_salute),
            altezza_barra
        )
    )

    
# Funzione per disegnare un suggerimento di interazione
def disegna_suggerimento_interazione(testo, posizione):

    # Creazione del testo
    testo_renderizzato = font_suggerimenti.render(
        testo,
        True,
        (255, 255, 255)
    )

    # Rettangolo del testo
    rettangolo_testo = testo_renderizzato.get_rect(
        center=posizione
    )

    # Sfondo semitrasparente
    sfondo = pygame.Surface(
        (
            rettangolo_testo.width + round(16 * scala_mondo),
            rettangolo_testo.height + round(10 * scala_mondo)
        ),
        pygame.SRCALPHA
    )

    sfondo.fill((0, 0, 0, 150))

    # Posizione dello sfondo
    rettangolo_sfondo = sfondo.get_rect(
        center=posizione
    )

    # Disegno dello sfondo e del testo
    schermo.blit(sfondo, rettangolo_sfondo)
    schermo.blit(testo_renderizzato, rettangolo_testo)

# Calcolo della posizione del suggerimento sopra un oggetto
def calcola_posizione_suggerimento(rettangolo, texture, camera_x, camera_y):

    # Conversione del punto di appoggio dell'oggetto
    posizione = converti_coordinate_schermo_effettive(
        rettangolo.centerx,
        rettangolo.bottom,
        camera_x,
        camera_y
    )

    # Posizionamento sopra la texture, con un margine di 20 pixel
    posizione = (
        posizione[0],
        posizione[1] - round((texture.get_height() + 20) * scala_mondo)
    )

    return posizione

# Funzione per disegnare l'animazione degli attacchi melee
def disegna_area_coltello(
    direzione,
    tempo_rimanente,
    camera_x,
    camera_y,
    portata,
    ampiezza
):

    # Calcolo della trasparenza durante l'animazione
    percentuale = tempo_rimanente / durata_animazione_coltello
    trasparenza = int(180 * percentuale)

    # Disegno del settore isometrico con i parametri reali dell'attacco
    disegna_settore_isometrico(
        (giocatore.centerx, giocatore.centery),
        direzione,
        ampiezza,
        portata,
        camera_x,
        camera_y,
        (40, 130, 255, int(trasparenza * 0.35)),
        (65, 160, 255, trasparenza)
    )

# Funzione per disegnare l'animazione degli attacchi della katana
def disegna_area_katana(
    direzione,
    tempo_rimanente,
    camera_x,
    camera_y,
    portata,
    ampiezza
):

    # Calcolo della trasparenza durante l'animazione della katana
    percentuale = tempo_rimanente / durata_animazione_katana
    trasparenza = int(180 * percentuale)

    # Disegno del settore della katana
    disegna_settore_isometrico(
        (giocatore.centerx, giocatore.centery),
        direzione,
        ampiezza,
        portata,
        camera_x,
        camera_y,
        (40, 130, 255, int(trasparenza * 0.35)),
        (65, 160, 255, trasparenza)
    )


# Funzione per disegnare l'animazione degli attacchi della kusarigama
def disegna_area_kusarigama(
    direzione,
    tempo_rimanente,
    camera_x,
    camera_y,
    portata,
    ampiezza
):

    # Calcolo della trasparenza durante l'animazione della kusarigama
    percentuale = tempo_rimanente / durata_animazione_kusarigama
    trasparenza = int(180 * percentuale)

    # Disegno del settore della kusarigama
    disegna_settore_isometrico(
        (giocatore.centerx, giocatore.centery),
        direzione,
        ampiezza,
        portata,
        camera_x,
        camera_y,
        (180, 100, 255, int(trasparenza * 0.35)),
        (200, 130, 255, trasparenza)
    )

# Generazione del chunk iniziale
ottieni_chunk(0, 0)

# alberi dei chunk
alberi_chunk = []

# Oggetti ambientali dei chunk
statue_chunk = []
fontane_chunk = []
librerie_chunk = []

# Chunk attualmente vicini al giocatore
chunk_attivi = []


# Funzione per aggiornare i chunk vicini al giocatore
def aggiorna_chunk():

    # Individuazione del chunk del giocatore
    giocatore_chunk_x = giocatore.centerx // dimensione_chunk_pixel
    giocatore_chunk_y = giocatore.centery // dimensione_chunk_pixel

    # Svuotamento della lista dei chunk attivi
    chunk_attivi.clear()

    # Generazione dei 25 chunk vicini
    for chunk_y in range(giocatore_chunk_y - 2, giocatore_chunk_y + 3):
        for chunk_x in range(giocatore_chunk_x - 2, giocatore_chunk_x + 3):

            # Generazione del chunk
            ottieni_chunk(chunk_x, chunk_y)

            # Aggiunta alla lista dei chunk attivi
            chunk_attivi.append((chunk_x, chunk_y))

    # Aggiornamento della lista dei alberi
    alberi_chunk.clear()

    # Aggiornamento degli oggetti ambientali
    statue_chunk.clear()
    fontane_chunk.clear()
    librerie_chunk.clear()

    # Aggiornamento degli oggetti dei chunk attivi
    for coordinate in chunk_attivi:
        statue, fontane, librerie = oggetti_chunk[coordinate]
        statue_chunk.extend(statue)
        fontane_chunk.extend(fontane)
        librerie_chunk.extend(librerie)

    # Aggiornamento dei alberi dei chunk attivi
    for chunk_x, chunk_y in chunk_attivi:
        alberi_chunk.extend(ottieni_alberi_chunk(chunk_x, chunk_y))

# Aggiornamento dell'orientamento di un nemico
def aggiorna_orientamento_nemico(nemico):

    identificativo = id(nemico)

    differenza = (
        (giocatore.centerx - nemico.centerx)
        - (giocatore.centery - nemico.centery)
    )

    # Zona neutra per evitare cambi continui di orientamento
    soglia_orientamento = 8

    # Aggiornamento solo oltre la soglia
    if differenza < -soglia_orientamento:
        orientamenti_nemici[identificativo] = True

    elif differenza > soglia_orientamento:
        orientamenti_nemici[identificativo] = False

    # Mantenimento dell'ultimo orientamento
    return orientamenti_nemici.get(identificativo, False)

# Area attualmente esplorata
zona_corrente = "hub"

# Posizione giocatore
posizione_giocatore = pygame.Vector2(385, 305)
giocatore = pygame.Rect(385, 305, 30, 20)
velocita = 300

# Orientamento del giocatore
# False = destra, True = sinistra
verso_sinistra_giocatore = False

# Direzione dell'ultimo sparo della pistola
verso_sinistra_attacco_pistola = False

# Ultimo orientamento valido dei nemici
orientamenti_nemici = {}

# Velocità originale del giocatore
velocita_base = velocita

# Fontane già utilizzate
fontane_utilizzate = set()

# Statue già utilizzate
statue_utilizzate = set()

# Quantità di salute recuperata dalle statue
cura_statua = 30

# Timer del potenziamento della fontana
tempo_buff_fontana = 0

# Durata del potenziamento
durata_buff_fontana = 20

# Moltiplicatore della velocità
moltiplicatore_velocita_fontana = 1.5

# Dash del giocatore
velocita_dash = 900
durata_dash = 0.2
cooldown_dash = 2

# Cooldown originale del dash
cooldown_dash_base = cooldown_dash

# Timer del dash e del cooldown
tempo_dash = 0
tempo_cooldown_dash = 0

# Direzione del dash
direzione_dash = pygame.Vector2(0, 0)

# Richiesta di attivazione del dash
richiesta_dash = False

# Stato della partita
gioco_terminato = False

# Stato della vittoria
gioco_vinto = False

# Controllo per evitare di registrare più volte la stessa run
run_registrata = False

# Riepilogo dell'ultima run conclusa
riepilogo_run = {
    "durata": 0,
    "uccisioni": 0,
    "livello": 1,
    "miniboss1": False,
    "miniboss2": False
}

# Timer della run
tempo_run = 0

# Durata massima della run (20 minuti)
durata_run = 20 * 60

# Sistema di esperienza
livello_giocatore = 1
esperienza_giocatore = 0
esperienza_necessaria = 100

# Raggio di raccolta delle sfere EXP
raggio_raccolta_exp_base = 40
raggio_raccolta_exp = raggio_raccolta_exp_base

# Sfere di esperienza presenti nel dungeon
sfere_exp = []

# Calamite presenti nel dungeon
calamite = []

# Pozioni presenti nel dungeon
pozioni = []

# Stato dell'effetto della calamita
calamita_attiva = False

# Velocità di attrazione delle sfere EXP
velocita_attrazione_exp = 900

# Controllo della generazione dei nemici speciali
miniboss1_generato = False
miniboss2_generato = False
boss_generato = False

# Miniboss sconfitti nella run corrente
miniboss1_sconfitto_run = False
miniboss2_sconfitto_run = False

# Salute del giocatore
salute_giocatore = 100
salute_massima = 100

# HP massimi originali del giocatore
salute_massima_base = salute_massima

# Rigenerazione passiva degli HP al secondo
rigenerazione_hp = 0.1

# Tempo di invulnerabilità dopo aver subito un attacco
tempo_invulnerabilita = 0

# Durata dell'invulnerabilità in secondi
durata_invulnerabilita = 1

# Nemici presenti nel dungeon
nemici = []

# Nemici ranged presenti nel dungeon
nemici_ranged = []

# Liste dei nemici speciali
miniboss1 = []
miniboss2 = []
boss = []

# Salute massima dei nemici speciali
salute_massima_miniboss1 = 300
salute_massima_miniboss2 = 450
salute_massima_boss = 1000

# Salute attuale dei nemici speciali
salute_nemici_speciali = {}

# Salute massima dei nemici normali e ranged
salute_massima_nemico = 40
salute_massima_nemico_ranged = 30

# Salute attuale dei nemici normali e ranged
salute_nemici = {}

# Numeri dei danni visualizzati sopra i nemici
numeri_danno = []

# Timer per la generazione dei nemici
timer_generazione_nemici = 0

# Intervallo tra una generazione e l'altra
intervallo_generazione_nemici = 3

# Numero massimo di nemici contemporaneamente
massimo_nemici = 20

# Timer per la generazione dei nemici ranged
timer_generazione_ranged = 0

# Intervallo tra una generazione e l'altra
intervallo_generazione_ranged = 8

# Numero massimo di nemici ranged contemporaneamente
massimo_nemici_ranged = 5

# Proiettili lanciati dai nemici ranged
proiettili_ranged = []

# Velocità dei proiettili
velocita_proiettile_ranged = 500

# Danno dei proiettili
danno_proiettile_ranged = 10

# Intervallo tra gli attacchi ranged
intervallo_attacco_ranged = 2

# Timer degli attacchi dei singoli nemici ranged
timer_attacchi_ranged = {}

# Attacchi ranged attualmente in preparazione
attacchi_ranged_in_preparazione = {}

# Durata della preparazione prima del colpo ranged
durata_preparazione_attacco_ranged = 0.65

# Portata massima dei proiettili
portata_proiettile_ranged = 500

# Parametri della pistola del giocatore
danno_pistola = 12
intervallo_attacco_pistola = 1.0
portata_pistola = 350
velocita_proiettile_pistola = 1000

# Parametri del coltello del giocatore
danno_coltello = 20
intervallo_attacco_coltello = 0.65
portata_coltello = 150

# Parametri della katana
danno_katana = 24
intervallo_attacco_katana = 0.65
portata_katana = 170

# Parametri dello scettro
danno_scettro = 15
intervallo_attacco_scettro = 1.0
portata_scettro = 450
velocita_proiettile_scettro = 750

# Parametri della kusarigama
danno_kusarigama = 18
intervallo_attacco_kusarigama = 0.85
portata_kusarigama_vicina = 150
portata_kusarigama_lontana = 350
ampiezza_kusarigama_lontana = math.radians(18)

# Ampiezza dell'attacco ravvicinato della kusarigama
ampiezza_attacco_kusarigama = math.radians(55)

# Parametri della balestra
danno_balestra = 30
intervallo_attacco_balestra = 1.25
portata_balestra = 600
velocita_proiettile_balestra = 1100

# Danni originali delle armi
danno_pistola_base = danno_pistola
danno_coltello_base = danno_coltello
danno_katana_base = danno_katana
danno_scettro_base = danno_scettro
danno_kusarigama_base = danno_kusarigama
danno_balestra_base = danno_balestra

# Gittate originali delle armi
portata_pistola_base = portata_pistola
portata_coltello_base = portata_coltello
portata_katana_base = portata_katana
portata_scettro_base = portata_scettro
portata_kusarigama_vicina_base = portata_kusarigama_vicina
portata_kusarigama_lontana_base = portata_kusarigama_lontana
portata_balestra_base = portata_balestra

# Numero di nemici attraversabili dai proiettili
penetrazione_proiettili = 0

# Probabilità di infliggere un colpo critico
probabilita_critico = 0

# Intervalli originali degli attacchi
intervallo_attacco_pistola_base = intervallo_attacco_pistola
intervallo_attacco_coltello_base = intervallo_attacco_coltello
intervallo_attacco_katana_base = intervallo_attacco_katana
intervallo_attacco_scettro_base = intervallo_attacco_scettro
intervallo_attacco_kusarigama_base = intervallo_attacco_kusarigama
intervallo_attacco_balestra_base = intervallo_attacco_balestra

# Timer degli attacchi del giocatore
timer_attacco_pistola = 0
timer_attacco_coltello = 0
timer_attacco_katana = 0
timer_attacco_scettro = 0
timer_attacco_kusarigama = 0
timer_attacco_balestra = 0

# Animazione dell'attacco del coltello
tempo_animazione_coltello = 0

# Animazione dell'attacco della katana
tempo_animazione_katana = 0

# Animazione dell'attacco della kusarigama
tempo_animazione_kusarigama = 0

# Durata delle animazioni melee
durata_animazione_coltello = 0.16
durata_animazione_katana = 0.16
durata_animazione_kusarigama = 0.16

# Direzione dell'ultimo attacco del coltello
direzione_attacco_coltello = pygame.Vector2(1, 0)

# Direzione dell'ultimo attacco della katana
direzione_attacco_katana = pygame.Vector2(1, 0)

# Direzione dell'ultimo attacco della kusarigama
direzione_attacco_kusarigama = pygame.Vector2(1, 0)

# Ampiezza dell'attacco del coltello: 55 gradi
ampiezza_attacco_coltello = math.radians(55)

# Parametri dell'ultimo attacco del coltello
portata_animazione_coltello = portata_coltello
ampiezza_animazione_coltello = ampiezza_attacco_coltello

# Parametri dell'ultimo attacco della katana
portata_animazione_katana = portata_katana
ampiezza_animazione_katana = math.radians(70)

# Parametri dell'ultimo attacco della kusarigama
portata_animazione_kusarigama = portata_kusarigama_vicina
ampiezza_animazione_kusarigama = ampiezza_attacco_kusarigama

# Proiettili sparati dal giocatore
proiettili_giocatore = []

# Danno inflitto dagli attacchi nemici
danno_nemico = 10

# Timer degli attacchi dei singoli nemici
timer_attacchi_nemici = {}

# Attacchi melee attualmente in preparazione
attacchi_in_preparazione_nemici = {}

# Distanza alla quale il nemico inizia a preparare l'attacco
portata_attacco_nemico = 100

# Portata effettiva del colpo melee
raggio_attacco_nemico = 85

# Ampiezza dell'attacco: 55 gradi complessivi
ampiezza_attacco_nemico = math.radians(55)

# Durata della preparazione prima del colpo
durata_preparazione_attacco_nemico = 0.40

# Intervallo tra un attacco e il successivo
intervallo_attacco_nemico = 1.0

# Orologio
clock = pygame.time.Clock()

# Font della schermata di sconfitta
font_sconfitta = pygame.font.SysFont(
    None,
    round(80 * min(scala_x, scala_y))
)

# Font del pulsante della schermata di sconfitta
font_pulsante_sconfitta = pygame.font.SysFont(
    None,
    round(40 * min(scala_x, scala_y))
)

# Font della schermata di selezione dell'arma
font_selezione_arma = pygame.font.SysFont("arial", 32)

# Pulsante X per chiudere la schermata delle armi
rettangolo_chiudi_armi = pygame.Rect(760, 110, 35, 35)
font_chiudi_armi = pygame.font.SysFont("arial", 30)

# Font per i suggerimenti di interazione
font_suggerimenti = pygame.font.Font(
    None,
    round(24 * scala_mondo)
)

# Font dei nomi delle armi
font_nome_arma = pygame.font.SysFont("arial", 20)

# Rettangolo del pulsante CONTINUA
rettangolo_pulsante_sconfitta = pygame.Rect(
    larg // 2 - round(100 * min(scala_x, scala_y)),
    alt - round(80 * scala_y),
    round(200 * min(scala_x, scala_y)),
    round(55 * min(scala_x, scala_y))
)

# Dimensioni della barra della salute
larghezza_barra_salute = 300
altezza_barra_salute = 22

# Colori della barra della salute
colore_salute = (200, 40, 40)
colore_sfondo_salute = (60, 60, 60)

# Dimensioni della barra della stamina
larghezza_barra_stamina = 300
altezza_barra_stamina = 12

# Colori della barra della stamina
colore_stamina = (240, 210, 40)
colore_sfondo_stamina = (60, 60, 60)

# Stato della schermata di selezione dell'arma
schermata_selezione_arma = False

# Stato della schermata degli achievement
schermata_achievement = False

# Stato della schermata delle statistiche
schermata_statistiche = False

# Prima posizione visualizzata nella lista degli achievement
indice_scroll_achievement = 0

# Numero di achievement visibili contemporaneamente
achievement_visibili = 6

# Stato della schermata di pausa
schermata_pausa = False

# Stato della schermata delle impostazioni
schermata_impostazioni = False

# Impostazioni audio predefinite
volume_musica = 100
volume_effetti = 100
volume_generale = 100
mostra_numeri_danno = True

# Percorso del file delle impostazioni
file_impostazioni_audio = "impostazioni_audio.json"

# Caricamento delle impostazioni salvate
if os.path.exists(file_impostazioni_audio):

    try:
        with open(file_impostazioni_audio, "r", encoding="utf-8") as file:
            impostazioni_audio_salvate = json.load(file)

        volume_musica = max(0, min(100, int(impostazioni_audio_salvate.get("volume_musica", 100))))
        volume_effetti = max(0, min(100, int(impostazioni_audio_salvate.get("volume_effetti", 100))))
        volume_generale = max(0, min(100, int(impostazioni_audio_salvate.get("volume_generale", 100))))
 
        # Caricamento della visualizzazione dei numeri dei danni
        valore_numeri_danno = impostazioni_audio_salvate.get(
            "mostra_numeri_danno",
            True
        )

        if isinstance(valore_numeri_danno, bool):
            mostra_numeri_danno = valore_numeri_danno

    except (OSError, json.JSONDecodeError, ValueError, TypeError):
        pass

# Salvataggio delle impostazioni audio
def salva_impostazioni_audio():

    impostazioni_audio = {
        "volume_musica": volume_musica,
        "volume_effetti": volume_effetti,
        "volume_generale": volume_generale,
        "mostra_numeri_danno": mostra_numeri_danno
    }

    with open(file_impostazioni_audio, "w", encoding="utf-8") as file:
        json.dump(impostazioni_audio, file, indent=4)


# Dizionario contenente tutti gli effetti sonori caricati
suoni = {}

# Aggiornamento del volume degli effetti sonori
def aggiorna_volume_effetti():

    volume_effettivo = (
        volume_effetti / 100
    ) * (
        volume_generale / 100
    )

    # Applicazione del volume a tutti gli effetti caricati
    for suono in suoni.values():
        suono.set_volume(volume_effettivo)


# Caricamento di un effetto sonoro
def carica_effetto(nome, percorso):

    try:

        suoni[nome] = pygame.mixer.Sound(percorso)

        # Applicazione immediata del volume corretto
        aggiorna_volume_effetti()

    except (pygame.error, OSError) as errore:

        print(f"Errore nel caricamento dell'audio {percorso}: {errore}")


# Riproduzione di un effetto sonoro
def riproduci_effetto(nome):

    suono = suoni.get(nome)

    if suono is not None:
        suono.play()


# Caricamento degli effetti sonori del giocatore
carica_effetto(
    "dash_giocatore",
    "assets/sounds/player/dash.wav"
)

carica_effetto(
    "danno_giocatore",
    "assets/sounds/player/danno.wav"
)

carica_effetto(
    "morte_giocatore",
    "assets/sounds/player/morte.wav"
)

carica_effetto(
    "level_up",
    "assets/sounds/player/level_up.wav"
)

# Caricamento degli effetti sonori delle armi
carica_effetto(
    "pistola_arma1",
    "assets/sounds/weapons/pistola.wav"
)

carica_effetto(
    "coltello_arma1",
    "assets/sounds/weapons/coltello.wav"
)

# Caricamento degli effetti sonori dei nemici normali
carica_effetto(
    "attacco_melee_nemico",
    "assets/sounds/enemies/attacco_melee.wav"
)

carica_effetto(
    "attacco_ranged_nemico",
    "assets/sounds/enemies/attacco_ranged.wav"
)

carica_effetto(
    "danno_nemico",
    "assets/sounds/enemies/danno.wav"
)

carica_effetto(
    "morte_nemico",
    "assets/sounds/enemies/morte.wav"
)

# Caricamento degli effetti sonori del primo miniboss
carica_effetto(
    "attacco_miniboss1",
    "assets/sounds/miniboss1/attacco.wav"
)

carica_effetto(
    "danno_miniboss1",
    "assets/sounds/miniboss1/danno.wav"
)

carica_effetto(
    "morte_miniboss1",
    "assets/sounds/miniboss1/morte.wav"
)

# Caricamento degli effetti sonori del secondo miniboss
carica_effetto(
    "attacco_miniboss2",
    "assets/sounds/miniboss2/attacco.wav"
)

carica_effetto(
    "danno_miniboss2",
    "assets/sounds/miniboss2/danno.wav"
)

carica_effetto(
    "morte_miniboss2",
    "assets/sounds/miniboss2/morte.wav"
)

# Caricamento degli effetti sonori del boss finale
carica_effetto(
    "apparizione_boss",
    "assets/sounds/boss/apparizione.wav"
)

carica_effetto(
    "danno_boss",
    "assets/sounds/boss/danno.wav"
)

carica_effetto(
    "morte_boss",
    "assets/sounds/boss/morte.wav"
)

# Caricamento degli effetti sonori dell'ambiente
carica_effetto(
    "interazione_ambiente",
    "assets/sounds/enivronment/interazione.wav"
)

carica_effetto(
    "portale_ambiente",
    "assets/sounds/enivronment/portale.wav"
)

# Caricamento degli effetti sonori dell'interfaccia
carica_effetto(
    "selezione_interfaccia",
    "assets/sounds/ui/selezione.wav"
)

carica_effetto(
    "conferma_interfaccia",
    "assets/sounds/ui/conferma.wav"
)

carica_effetto(
    "pausa_interfaccia",
    "assets/sounds/ui/pausa.wav"
)

carica_effetto(
    "game_over_interfaccia",
    "assets/sounds/ui/game_over.wav"
)

# Percorso del file degli achievement
file_achievement = "achievement.json"

# Achievement già sbloccati
achievement_sbloccati = set()

# Coda delle notifiche degli achievement
notifiche_achievement = []

# Achievement attualmente mostrato
notifica_achievement_corrente = None

# Tempo rimanente della notifica
timer_notifica_achievement = 0

# Statistiche permanenti utilizzate dagli achievement
statistiche_achievement = {
    "uccisioni_totali": 0,
    "uccisioni_speciali": 0,
    "sfere_exp_raccolte": 0,
    "calamite_raccolte": 0,
    "pozioni_raccolte": 0,

    # Statistiche generali delle run
    "partite_giocate": 0,
    "vittorie": 0,
    "tempo_totale": 0
}

# Caricamento dei dati salvati
if os.path.exists(file_achievement):

    try:
        with open(file_achievement, "r", encoding="utf-8") as file:
            dati_achievement = json.load(file)

        # Compatibilità con il vecchio formato del salvataggio
        if isinstance(dati_achievement, list):

            achievement_sbloccati = {
                identificativo
                for identificativo in dati_achievement
                if isinstance(identificativo, str)
            }

        # Caricamento del nuovo formato
        elif isinstance(dati_achievement, dict):

            elenco_sbloccati = dati_achievement.get("sbloccati", [])

            if isinstance(elenco_sbloccati, list):
                achievement_sbloccati = {
                    identificativo
                    for identificativo in elenco_sbloccati
                    if isinstance(identificativo, str)
                }

            statistiche_salvate = dati_achievement.get("statistiche", {})

            if isinstance(statistiche_salvate, dict):

                for nome in statistiche_achievement:

                    valore = statistiche_salvate.get(nome, 0)

                    if isinstance(valore, int) and not isinstance(valore, bool) and valore >= 0:
                        statistiche_achievement[nome] = valore

    except (OSError, json.JSONDecodeError):
        achievement_sbloccati = set()

# Funzione per salvare gli achievement e le statistiche
def salva_achievement():

    dati_achievement = {
        "sbloccati": sorted(achievement_sbloccati),
        "statistiche": statistiche_achievement
    }

    with open(file_achievement, "w", encoding="utf-8") as file:
        json.dump(
            dati_achievement,
            file,
            indent=4,
            ensure_ascii=False
        )

# Funzione per registrare una statistica
def incrementa_statistica(nome, quantita=1):

    # Creazione della statistica, se non esiste
    if nome not in statistiche_achievement:
        statistiche_achievement[nome] = 0

    # Aggiornamento del valore
    statistiche_achievement[nome] += quantita

    # Salvataggio immediato
    salva_achievement()

    return statistiche_achievement[nome]

# Funzione per registrare la conclusione di una run
def registra_fine_run():

    global run_registrata

    # Evita registrazioni multiple della stessa partita
    if run_registrata:
        return

    # Registra la partita giocata
    statistiche_achievement["partite_giocate"] += 1

    # Registra la vittoria, se ottenuta
    if gioco_vinto:
        statistiche_achievement["vittorie"] += 1

    # Aggiorna il tempo totale giocato
    durata_run_attuale = round(tempo_run)

    statistiche_achievement["tempo_totale"] += durata_run_attuale

    # Salvataggio dei dati per la schermata di fine run
    riepilogo_run["durata"] = durata_run_attuale
    riepilogo_run["uccisioni"] = uccisioni_run
    riepilogo_run["livello"] = livello_giocatore
    riepilogo_run["miniboss1"] = miniboss1_sconfitto_run
    riepilogo_run["miniboss2"] = miniboss2_sconfitto_run

    # Segna la run come registrata
    run_registrata = True

    # Salvataggio delle statistiche
    salva_achievement()

# Funzione per sbloccare un achievement
def sblocca_achievement(identificativo):

    # Controllo che non sia già stato sbloccato
    if identificativo in achievement_sbloccati:
        return False

    # Aggiunta dell'achievement
    achievement_sbloccati.add(identificativo)

    # Salvataggio immediato
    salva_achievement()

    # Recupero dei dati dell'achievement
    achievement = next(
        (
            elemento
            for elemento in achievement_disponibili
            if elemento["id"] == identificativo
        ),
        None
    )

    # Aggiunta della notifica alla coda
    if achievement is not None:
        notifiche_achievement.append(achievement)

    return True

# Recupero dei contatori permanenti
uccisioni_totali = statistiche_achievement["uccisioni_totali"]
uccisioni_speciali = statistiche_achievement["uccisioni_speciali"]

# Contatore delle eliminazioni nella run corrente
uccisioni_run = 0

# Catalogo completo degli achievement
achievement_disponibili = [

    # PROGRESSIONE
    {
        "id": "principiante",
        "nome": "Principiante",
        "categoria": "Progressione",
        "descrizione": "Raggiungi il livello 5.",
        "obiettivo": 5,
        "icona": "assets/images/achievements/principiante.png"
    },
    {
        "id": "in_crescita",
        "nome": "In crescita",
        "categoria": "Progressione",
        "descrizione": "Raggiungi il livello 10.",
        "obiettivo": 10,
        "icona": "assets/images/achievements/in_crescita.png"
    },
    {
        "id": "veterano",
        "nome": "Veterano",
        "categoria": "Progressione",
        "descrizione": "Raggiungi il livello 20.",
        "obiettivo": 20,
        "icona": "assets/images/achievements/veterano.png"
    },
    {
        "id": "leggenda",
        "nome": "Leggenda",
        "categoria": "Progressione",
        "descrizione": "Raggiungi il livello 30.",
        "obiettivo": 30,
        "icona": "assets/images/achievements/leggenda.png"
    },
    {
        "id": "inarrestabile",
        "nome": "Inarrestabile",
        "categoria": "Progressione",
        "descrizione": "Raggiungi il livello 40.",
        "obiettivo": 40,
        "icona": "assets/images/achievements/inarrestabile.png"
    },
    {
        "id": "oltre_ogni_limite",
        "nome": "Oltre ogni limite",
        "categoria": "Progressione",
        "descrizione": "Raggiungi il livello 50.",
        "obiettivo": 50,
        "icona": "assets/images/achievements/oltre_ogni_limite.png"
    },

    # COMBATTIMENTO
    {
        "id": "primo_sangue",
        "nome": "Primo sangue",
        "categoria": "Combattimento",
        "descrizione": "Uccidi il tuo primo nemico.",
        "obiettivo": 1,
        "icona": "assets/images/achievements/primo_sangue.png"
    },
    {
        "id": "sterminatore",
        "nome": "Sterminatore",
        "categoria": "Combattimento",
        "descrizione": "Uccidi 100 nemici.",
        "obiettivo": 100,
        "icona": "assets/images/achievements/sterminatore.png"
    },
    {
        "id": "carneficina",
        "nome": "Carneficina",
        "categoria": "Combattimento",
        "descrizione": "Uccidi 1.000 nemici.",
        "obiettivo": 1000,
        "icona": "assets/images/achievements/carneficina.png"
    },
    {
        "id": "apocalisse",
        "nome": "Apocalisse",
        "categoria": "Combattimento",
        "descrizione": "Uccidi 10.000 nemici.",
        "obiettivo": 10000,
        "icona": "assets/images/achievements/apocalisse.png"
    },
    {
        "id": "cacciatore",
        "nome": "Cacciatore",
        "categoria": "Combattimento",
        "descrizione": "Uccidi 100 nemici speciali.",
        "obiettivo": 100,
        "icona": "assets/images/achievements/cacciatore.png"
    },
    {
        "id": "nemmeno_un_superstite",
        "nome": "Nemmeno un superstite",
        "categoria": "Combattimento",
        "descrizione": "Uccidi 500 nemici in una singola run.",
        "obiettivo": 500,
        "icona": "assets/images/achievements/nemmeno_un_superstite.png"
    },

    # SOPRAVVIVENZA
    {
        "id": "sopravvissuto",
        "nome": "Sopravvissuto",
        "categoria": "Sopravvivenza",
        "descrizione": "Completa la tua prima run.",
        "obiettivo": 1,
        "icona": "assets/images/achievements/sopravvissuto.png"
    },
    {
        "id": "ancora_in_piedi",
        "nome": "Ancora in piedi",
        "categoria": "Sopravvivenza",
        "descrizione": "Sopravvivi per 5 minuti.",
        "obiettivo": 300,
        "icona": "assets/images/achievements/ancora_in_piedi.png"
    },
    {
        "id": "resistenza",
        "nome": "Resistenza",
        "categoria": "Sopravvivenza",
        "descrizione": "Sopravvivi per 10 minuti.",
        "obiettivo": 600,
        "icona": "assets/images/achievements/resistenza.png"
    },
    {
        "id": "ultimo_respiro",
        "nome": "Ultimo respiro",
        "categoria": "Sopravvivenza",
        "descrizione": "Raggiungi il minuto 20.",
        "obiettivo": 1200,
        "icona": "assets/images/achievements/ultimo_respiro.png"
    },
    {
        "id": "vittoria_perfetta",
        "nome": "Vittoria perfetta",
        "categoria": "Sopravvivenza",
        "descrizione": "Completa una run senza morire.",
        "obiettivo": 1,
        "icona": "assets/images/achievements/vittoria_perfetta.png"
    },

    # OGGETTI E RACCOLTA
    {
        "id": "collezionista",
        "nome": "Collezionista",
        "categoria": "Oggetti e raccolta",
        "descrizione": "Raccogli 100 sfere EXP.",
        "obiettivo": 100,
        "icona": "assets/images/achievements/collezionista.png"
    },
    {
        "id": "accumulatore",
        "nome": "Accumulatore",
        "categoria": "Oggetti e raccolta",
        "descrizione": "Raccogli 1.000 sfere EXP.",
        "obiettivo": 1000,
        "icona": "assets/images/achievements/accumulatore.png"
    },
    {
        "id": "una_calamita_tira_laltra",
        "nome": "Una calamita tira l'altra",
        "categoria": "Oggetti e raccolta",
        "descrizione": "Raccogli la tua prima calamita.",
        "obiettivo": 1,
        "icona": "assets/images/achievements/una_calamita_tira_laltra.png"
    },
    {
        "id": "magnetismo",
        "nome": "Magnetismo",
        "categoria": "Oggetti e raccolta",
        "descrizione": "Raccogli 10 calamite.",
        "obiettivo": 10,
        "icona": "assets/images/achievements/magnetismo.png"
    },
    {
        "id": "attrazione_fatale",
        "nome": "Attrazione fatale",
        "categoria": "Oggetti e raccolta",
        "descrizione": "Raccogli 50 calamite.",
        "obiettivo": 50,
        "icona": "assets/images/achievements/attrazione_fatale.png"
    },

    # ACHIEVEMENT DELLE POZIONI
    {
        "id": "prima_pozione",
        "nome": "Prima pozione",
        "categoria": "Oggetti e raccolta",
        "descrizione": "Raccogli la tua prima pozione.",
        "obiettivo": 1,
        "icona": "assets/images/achievements/prima_pozione.png"
    },
    {
        "id": "scorta_medica",
        "nome": "Scorta medica",
        "categoria": "Oggetti e raccolta",
        "descrizione": "Raccogli 10 pozioni.",
        "obiettivo": 10,
        "icona": "assets/images/achievements/scorta_medica.png"
    },
    {
        "id": "alchimista",
        "nome": "Alchimista",
        "categoria": "Oggetti e raccolta",
        "descrizione": "Raccogli 50 pozioni.",
        "obiettivo": 50,
        "icona": "assets/images/achievements/alchimista.png"
    },

    # ACHIEVEMENT PARTICOLARI
    {
        "id": "benvenuto_all_inferno",
        "nome": "Benvenuto all'inferno",
        "categoria": "Particolari",
        "descrizione": "Muori per la prima volta.",
        "obiettivo": 1,
        "icona": "assets/images/achievements/benvenuto_all_inferno.png"
    },
    {
        "id": "non_era_giornata",
        "nome": "Non era giornata",
        "categoria": "Particolari",
        "descrizione": "Muori entro il primo minuto di una run.",
        "obiettivo": 60,
        "icona": "assets/images/achievements/non_era_giornata.png"
    },
    {
        "id": "prima_grande_minaccia",
        "nome": "La prima grande minaccia",
        "categoria": "Particolari",
        "descrizione": "Sconfiggi il primo miniboss.",
        "obiettivo": 1,
        "icona": "assets/images/achievements/prima_grande_minaccia.png"
    },
    {
        "id": "cacciatore_di_taglie",
        "nome": "Cacciatore di taglie",
        "categoria": "Particolari",
        "descrizione": "Sconfiggi entrambi i miniboss.",
        "obiettivo": 2,
        "icona": "assets/images/achievements/cacciatore_di_taglie.png"
    },
    {
        "id": "fine_dei_giochi",
        "nome": "Fine dei giochi",
        "categoria": "Particolari",
        "descrizione": "Sconfiggi il boss finale.",
        "obiettivo": 1,
        "icona": "assets/images/achievements/fine_dei_giochi.png"
    }
]

# Caricamento delle icone degli achievement
icone_achievement = {}

for achievement in achievement_disponibili:

    # Caricamento della texture originale
    icona = pygame.image.load(
        achievement["icona"]
    ).convert_alpha()

    # Salvataggio della texture
    icone_achievement[achievement["id"]] = icona

# Slider audio attualmente trascinato
slider_audio_attivo = None

# Stato della schermata di level-up
schermata_level_up = False

# Carte proposte durante il level-up
carte_level_up = []

# Rettangoli delle tre carte
rettangoli_carte = [
    pygame.Rect(115, 205, 220, 310),
    pygame.Rect(370, 205, 220, 310),
    pygame.Rect(625, 205, 220, 310)
]

# Reroll disponibili durante la run
reroll_rimanenti = 5

# Rettangoli dei pulsanti REROLL
rettangoli_reroll = [
    pygame.Rect(155, 525, 140, 36),
    pygame.Rect(410, 525, 140, 36),
    pygame.Rect(665, 525, 140, 36)
]

# Rarità delle carte
rarita_carte = {
    "Comune": {
        "colore": (180, 180, 180)
    },
    "Rara": {
        "colore": (65, 145, 255)
    },
    "Epica": {
        "colore": (175, 75, 255)
    },
    "Leggendaria": {
        "colore": (255, 195, 45)
    }
}

# Catalogo delle carte disponibili
carte_disponibili = [

    {
        "id": "velocita",
        "nome": "Velocità",
        "descrizione": "Aumenta la velocità di movimento.",
        "valori": {
            "Comune": 5,
            "Rara": 8,
            "Epica": 12,
            "Leggendaria": 16
        }
    },

    {
        "id": "velocita_attacco",
        "nome": "Velocità d'attacco",
        "descrizione": "Aumenta la frequenza degli attacchi.",
        "valori": {
            "Comune": 5,
            "Rara": 8,
            "Epica": 12,
            "Leggendaria": 16
        }
    },

    {
        "id": "raggio_exp",
        "nome": "Raccolta EXP",
        "descrizione": "Aumenta il raggio di raccolta di EXP e calamite.",
        "valori": {
            "Comune": 10,
            "Rara": 20,
            "Epica": 30,
            "Leggendaria": 45
        }
    },

    {
        "id": "quantita_exp",
        "nome": "Esperienza aumentata",
        "descrizione": "Aumenta l'EXP rilasciata dai nemici.",
        "valori": {
            "Comune": 10,
            "Rara": 20,
            "Epica": 30,
            "Leggendaria": 40
        }
    },

    {
        "id": "danno",
        "nome": "Danno aumentato",
        "descrizione": "Aumenta il danno inflitto.",
        "valori": {
            "Comune": 5,
            "Rara": 8,
            "Epica": 12,
            "Leggendaria": 16
        }
    },

    {
        "id": "salute_massima",
        "nome": "Vitalità",
        "descrizione": "Aumenta gli hp massimi.",
        "valori": {
            "Comune": 10,
            "Rara": 20,
            "Epica": 30,
            "Leggendaria": 40
        }
    },

    {
        "id": "rigenerazione",
        "nome": "Rigenerazione",
        "descrizione": "Rigenera passivamente gli hp.",
        "valori": {
            "Comune": 0.5,
            "Rara": 1,
            "Epica": 1.5,
            "Leggendaria": 2
        }
    },

    {
        "id": "critico",
        "nome": "Colpo critico",
        "descrizione": "Aumenta la probabilità di infliggere danni critici.",
        "valori": {
            "Comune": 3,
            "Rara": 5,
            "Epica": 8,
            "Leggendaria": 12
        }
    },

    {
        "id": "penetrazione",
        "nome": "Penetrazione",
        "descrizione": "Permette agli attacchi di attraversare più nemici.",
        "valori": {
            "Comune": 1,
            "Rara": 1,
            "Epica": 2,
            "Leggendaria": 3
        }
    },

    {
        "id": "gittata",
        "nome": "Gittata aumentata",
        "descrizione": "Aumenta la gittata degli attacchi.",
        "valori": {
            "Comune": 10,
            "Rara": 15,
            "Epica": 20,
            "Leggendaria": 30
        }
    },

    {
        "id": "danno_boss",
        "nome": "Cacciatore di boss",
        "descrizione": "Aumenta i danni contro boss e miniboss.",
        "valori": {
            "Comune": 10,
            "Rara": 15,
            "Epica": 20,
            "Leggendaria": 30
        }
    },

    {
        "id": "lifesteal",
        "nome": "Lifesteal",
        "descrizione": "Converte parte dei danni inflitti in salute.",
        "valori": {
            "Comune": 2,
            "Rara": 3,
            "Epica": 5,
            "Leggendaria": 8
        }
    },

    {
        "id": "cooldown_dash",
        "nome": "Dash rapido",
        "descrizione": "Riduce il tempo di ricarica del dash.",
        "valori": {
            "Comune": 5,
            "Rara": 8,
            "Epica": 12,
            "Leggendaria": 18
        }
    }
]

# Bonus accumulati dalle carte durante la run
bonus_carte = {
    carta["id"]: 0
    for carta in carte_disponibili
}

# Probabilità di comparsa delle rarità
probabilita_rarita = {
    "Comune": 60,
    "Rara": 25,
    "Epica": 12,
    "Leggendaria": 3
}


# Generazione delle carte del level-up
def genera_carte_level_up(numero_carte=3, carte_escluse=None):

    # Preparazione delle carte da poter estrarre
    if carte_escluse is None:
        carte_escluse = []

    carte_disponibili_filtrate = [
        carta for carta in carte_disponibili
        if carta["id"] not in carte_escluse
    ]

    # Estrazione delle carte senza doppioni
    carte_estratte = random.sample(
        carte_disponibili_filtrate,
        numero_carte
    )

    # Preparazione delle carte generate
    carte_generate = []

    for carta in carte_estratte:

        # Estrazione casuale della rarità
        rarita = random.choices(
            list(probabilita_rarita.keys()),
            weights=list(probabilita_rarita.values()),
            k=1
        )[0]

        # Creazione della carta
        carta_generata = {
            "id": carta["id"],
            "nome": carta["nome"],
            "descrizione": carta["descrizione"],
            "rarita": rarita,
            "colore": rarita_carte[rarita]["colore"],
            "valore": carta["valori"][rarita]
        }

        carte_generate.append(carta_generata)

    return carte_generate

# Arma selezionata per la prossima run
arma_selezionata = 1

# Pulsanti della schermata di selezione dell'arma
rettangolo_arma1 = pygame.Rect(210, 190, 130, 130)
rettangolo_arma2 = pygame.Rect(415, 190, 130, 130)
rettangolo_arma3 = pygame.Rect(620, 190, 130, 130)
rettangolo_arma4 = pygame.Rect(312, 370, 130, 130)
rettangolo_arma5 = pygame.Rect(517, 370, 130, 130)


# Funzione per azzerare completamente i dati della run
def azzera_stato_run(ritorno_hub=False):

    global posizione_giocatore
    global velocita
    global salute_giocatore, salute_massima
    global rigenerazione_hp
    global tempo_buff_fontana
    global cooldown_dash, tempo_dash, tempo_cooldown_dash
    global direzione_dash, richiesta_dash
    global gioco_terminato, tempo_run
    global livello_giocatore, esperienza_giocatore, esperienza_necessaria
    global raggio_raccolta_exp
    global miniboss1_generato, miniboss2_generato, boss_generato
    global danno_pistola, danno_coltello
    global danno_katana, danno_scettro, danno_kusarigama, danno_balestra
    global intervallo_attacco_pistola, intervallo_attacco_coltello
    global intervallo_attacco_katana, intervallo_attacco_scettro
    global intervallo_attacco_kusarigama, intervallo_attacco_balestra
    global portata_pistola, portata_coltello
    global portata_katana, portata_scettro
    global portata_kusarigama_vicina, portata_kusarigama_lontana
    global portata_balestra
    global probabilita_critico, penetrazione_proiettili
    global timer_attacco_pistola, timer_attacco_coltello
    global timer_attacco_katana, timer_attacco_scettro
    global timer_attacco_kusarigama, timer_attacco_balestra
    global tempo_animazione_coltello, direzione_attacco_coltello
    global tempo_animazione_katana, direzione_attacco_katana
    global tempo_animazione_kusarigama, direzione_attacco_kusarigama    
    global timer_generazione_nemici, timer_generazione_ranged
    global tempo_invulnerabilita
    global schermata_level_up, schermata_pausa, schermata_impostazioni
    global carte_level_up, reroll_rimanenti, slider_audio_attivo
    global zona_corrente
    global calamita_attiva
    global uccisioni_run
    global gioco_vinto
    global miniboss1_sconfitto_run, miniboss2_sconfitto_run

    # Ritorno all'hub, se richiesto
    if ritorno_hub:

        zona_corrente = "hub"

        # Ripristino della posizione del giocatore
        posizione_giocatore.update(385, 305)
        giocatore.topleft = (385, 305)

    # Ripristino delle statistiche del giocatore
    velocita = velocita_base
    salute_massima = salute_massima_base
    salute_giocatore = salute_massima_base
    rigenerazione_hp = 0.1

    # Ripristino delle armi
    danno_pistola = danno_pistola_base
    danno_coltello = danno_coltello_base
    danno_katana = danno_katana_base
    danno_scettro = danno_scettro_base
    danno_kusarigama = danno_kusarigama_base
    danno_balestra = danno_balestra_base

    intervallo_attacco_pistola = intervallo_attacco_pistola_base
    intervallo_attacco_coltello = intervallo_attacco_coltello_base
    intervallo_attacco_katana = intervallo_attacco_katana_base
    intervallo_attacco_scettro = intervallo_attacco_scettro_base
    intervallo_attacco_kusarigama = intervallo_attacco_kusarigama_base
    intervallo_attacco_balestra = intervallo_attacco_balestra_base

    portata_pistola = portata_pistola_base
    portata_coltello = portata_coltello_base
    portata_katana = portata_katana_base
    portata_scettro = portata_scettro_base
    portata_kusarigama_vicina = portata_kusarigama_vicina_base
    portata_kusarigama_lontana = portata_kusarigama_lontana_base
    portata_balestra = portata_balestra_base

    # Ripristino dei bonus speciali
    raggio_raccolta_exp = raggio_raccolta_exp_base
    probabilita_critico = 0
    penetrazione_proiettili = 0

    # Ripristino del dash
    cooldown_dash = cooldown_dash_base
    tempo_dash = 0
    tempo_cooldown_dash = 0
    direzione_dash = pygame.Vector2(0, 0)
    richiesta_dash = False

    # Ripristino dei timer degli attacchi
    timer_attacco_pistola = 0
    timer_attacco_coltello = 0
    tempo_animazione_coltello = 0
    tempo_animazione_katana = 0
    tempo_animazione_kusarigama = 0
    timer_attacco_katana = 0
    timer_attacco_scettro = 0
    timer_attacco_kusarigama = 0
    timer_attacco_balestra = 0
    direzione_attacco_coltello = pygame.Vector2(1, 0)
    direzione_attacco_katana = pygame.Vector2(1, 0)
    direzione_attacco_kusarigama = pygame.Vector2(1, 0)

    # Ripristino dell'invulnerabilità e delle fontane
    tempo_invulnerabilita = 0
    tempo_buff_fontana = 0
    fontane_utilizzate.clear()
    statue_utilizzate.clear()

    # Azzeramento del timer e dell'esperienza
    tempo_run = 0

    # Azzeramento delle eliminazioni della run
    uccisioni_run = 0

    livello_giocatore = 1
    esperienza_giocatore = 0
    esperienza_necessaria = 100

    # Azzeramento dei bonus delle carte
    for identificativo in bonus_carte:
        bonus_carte[identificativo] = 0

    carte_level_up.clear()
    reroll_rimanenti = 5

    # Chiusura delle schermate temporanee
    schermata_level_up = False
    schermata_pausa = False
    schermata_impostazioni = False
    slider_audio_attivo = None

    # Rimozione delle sfere EXP
    sfere_exp.clear()

    # Rimozione delle calamite
    calamite.clear()

    # Rimozione delle pozioni
    pozioni.clear()

    # Disattivazione dell'effetto della calamita
    calamita_attiva = False

    # Rimozione dei nemici
    nemici.clear()
    nemici_ranged.clear()
    miniboss1.clear()
    miniboss2.clear()
    boss.clear()

    # Rimozione delle informazioni sulla salute dei nemici
    salute_nemici.clear()
    salute_nemici_speciali.clear()

    # Rimozione dei numeri dei danni
    numeri_danno.clear()

    # Rimozione dei proiettili
    proiettili_giocatore.clear()
    proiettili_ranged.clear()

    # Ripristino dei miniboss e del boss
    miniboss1_generato = False
    miniboss2_generato = False
    boss_generato = False

    # Azzeramento delle sconfitte dei miniboss nella run
    miniboss1_sconfitto_run = False
    miniboss2_sconfitto_run = False

    # Azzeramento dei timer degli attacchi nemici
    timer_attacchi_nemici.clear()
    timer_attacchi_ranged.clear()
    attacchi_ranged_in_preparazione.clear()
    attacchi_in_preparazione_nemici.clear()

    # Azzeramento dei timer di generazione
    timer_generazione_nemici = 0
    timer_generazione_ranged = 0

    # Ripristino dello stato della partita
    gioco_terminato = False
    gioco_vinto = False
    run_registrata = False

# Funzione per generare una nuova mappa casuale
def genera_nuovo_dungeon():

    global seme_partita

    # Creazione di un nuovo seed
    seme_partita = random.randrange(0, 2**32)

    # Cancellazione dei chunk precedenti
    chunk_generati.clear()
    alberi_chunk_cache.clear()
    oggetti_chunk.clear()

    # Cancellazione delle liste dei chunk attivi
    chunk_attivi.clear()
    alberi_chunk.clear()
    statue_chunk.clear()
    fontane_chunk.clear()
    librerie_chunk.clear()

# Controllo esecuzione
running = True

# Impostazioni iniziali della telecamera
camera_x = giocatore.centerx
camera_y = giocatore.centery

# Tempo delle animazioni, bloccato durante le pause
tempo_animazioni = 0.0

# Stato iniziale della camminata del giocatore
giocatore_in_movimento = False

# Main
while running:

    # Secondi dall'ultimo fotogramma
    dt = clock.tick(240) / 1000

    # Blocco del tempo durante la consultazione delle statistiche
    if schermata_statistiche:
        dt = 0

    # Aggiornamento del volume della musica
    aggiorna_volume_musica()

    # Cambio automatico della musica in base alla zona

    # Musica del boss finale
    if (
        zona_corrente == "dungeon"
        and boss_generato
        and musica_corrente != "boss"
    ):

        pygame.mixer.music.load("assets/sounds/musica_boss.mp3")
        pygame.mixer.music.play(-1)

        musica_corrente = "boss"

    # Musica normale del dungeon
    elif zona_corrente == "dungeon" and musica_corrente != "dungeon":

        pygame.mixer.music.load("assets/sounds/musica_run1.mp3")
        pygame.mixer.music.play(-1)

        musica_corrente = "dungeon"

    # Musica dell'hub
    elif zona_corrente == "hub" and musica_corrente != "hub":

        pygame.mixer.music.load("assets/sounds/musica_hub.mp3")
        pygame.mixer.music.play(-1)

        musica_corrente = "hub"

    # Blocco del tempo durante le schermate
    if (
        schermata_selezione_arma
        or schermata_pausa
        or schermata_level_up
        or schermata_achievement
    ):

        dt = 0

    # Blocco del tempo durante la selezione dell'arma
    if schermata_selezione_arma:
        dt = 0

    # Aggiornamento dei numeri dei danni
    for numero in numeri_danno[:]:

        # Riduzione del tempo di visualizzazione
        numero["timer"] -= dt

        # Movimento verso l'alto
        numero["posizione"].y -= 35 * dt

        # Rimozione dei numeri scaduti
        if numero["timer"] <= 0:
            numeri_danno.remove(numero)

    # Rimozione dei numeri se la visualizzazione è disattivata
    if not mostra_numeri_danno:
        numeri_danno.clear()

    # Aggiornamento delle notifiche degli achievement
    if zona_corrente == "dungeon":

        # Avvio della prossima notifica
        if notifica_achievement_corrente is None and notifiche_achievement:

            notifica_achievement_corrente = notifiche_achievement.pop(0)
            timer_notifica_achievement = 4.0

        # Aggiornamento della durata
        if notifica_achievement_corrente is not None:

            timer_notifica_achievement -= dt

            # Chiusura della notifica
            if timer_notifica_achievement <= 0:

                notifica_achievement_corrente = None

    # Aggiornamento del timer della run
    if zona_corrente == "dungeon" and not gioco_terminato:

        tempo_run += dt

        # Limite massimo di 20 minuti
        if tempo_run > durata_run:
            tempo_run = durata_run

    # Controllo degli achievement di sopravvivenza
    if zona_corrente == "dungeon":

        if tempo_run >= 5 * 60:
            sblocca_achievement("ancora_in_piedi")

        if tempo_run >= 10 * 60:
            sblocca_achievement("resistenza")

        if tempo_run >= 20 * 60:
            sblocca_achievement("ultimo_respiro")

    # Progressione della difficoltà in base al tempo della run
    progresso_run = min(tempo_run / durata_run, 1)

    # Parametri dei nemici melee
    massimo_nemici_attuale = round(20 + 30 * progresso_run)
    intervallo_generazione_nemici_attuale = 1.8 - 1.0 * progresso_run
    velocita_nemico_attuale = 120 + 25 * progresso_run
    danno_nemico_attuale = round(10 + 5 * progresso_run)

    # Parametri dei nemici ranged
    massimo_nemici_ranged_attuale = round(4 + 8 * progresso_run)
    intervallo_generazione_ranged_attuale = 5 - 2 * progresso_run
    velocita_nemico_ranged_attuale = 100 + 15 * progresso_run
    danno_proiettile_ranged_attuale = round(10 + 5 * progresso_run)

    # Aggiornamento del timer di invulnerabilità
    if tempo_invulnerabilita > 0:
        tempo_invulnerabilita -= dt

        if tempo_invulnerabilita < 0:
            tempo_invulnerabilita = 0

    # Aggiornamento del timer del potenziamento della fontana
    if tempo_buff_fontana > 0:

        tempo_buff_fontana -= dt

        if tempo_buff_fontana < 0:
            tempo_buff_fontana = 0

    # Creazione dinamica dei pulsanti della pausa
    pulsanti_pausa = []

    # Dimensioni dei pulsanti
    larghezza_pulsante_pausa = 260
    altezza_pulsante_pausa = 52
    spazio_pulsanti_pausa = 16

    # Pulsanti disponibili nella schermata principale
    if schermata_pausa and not schermata_impostazioni:

        etichette_pausa = [
            "CONTINUA",
            "IMPOSTAZIONI"
        ]

        # Il pulsante per uscire dalla run appare solo nel dungeon
        if zona_corrente == "dungeon":
            etichette_pausa.append("ESCI DALLA RUN")

        etichette_pausa.append("ESCI DAL GIOCO")

        # Calcolo dell'altezza complessiva dei pulsanti
        altezza_totale_pulsanti = (
            len(etichette_pausa) * altezza_pulsante_pausa
            + (len(etichette_pausa) - 1) * spazio_pulsanti_pausa
        )

        # Posizione iniziale, centrata nel pannello
        inizio_pulsanti_y = round(
            320 - altezza_totale_pulsanti / 2
        )

        # Creazione dei rettangoli
        for indice, etichetta in enumerate(etichette_pausa):

            posizione_y = (
                inizio_pulsanti_y
                + indice * (altezza_pulsante_pausa + spazio_pulsanti_pausa)
            )

            rettangolo = pygame.Rect(
                350,
                posizione_y,
                larghezza_pulsante_pausa,
                altezza_pulsante_pausa
            )

            pulsanti_pausa.append((etichetta, rettangolo))

    # Pulsante per tornare dalle impostazioni
    rettangolo_indietro_impostazioni = pygame.Rect(
        350, 478, 260, 52
    )

    # Pulsante per attivare o disattivare i numeri dei danni
    rettangolo_toggle_numeri_danno = pygame.Rect(
        390, 438, 180, 34
    )

    # Barre di regolazione del volume
    rettangolo_slider_generale = pygame.Rect(390, 245, 180, 12)
    rettangolo_slider_musica = pygame.Rect(390, 315, 180, 12)
    rettangolo_slider_effetti = pygame.Rect(390, 385, 180, 12)

    # Gestione degli eventi
    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            running = False


        # Scorrimento della bacheca degli achievement
        if evento.type == pygame.MOUSEWHEEL and schermata_achievement:

            # Recupero della posizione del mouse
            posizione_mouse = pygame.mouse.get_pos()

            # Conversione alle dimensioni originali dell'interfaccia
            posizione_mouse_interfaccia = (
                round(posizione_mouse[0] * 960 / larg),
                round(posizione_mouse[1] * 640 / alt)
            )

            # Area della lista degli achievement
            area_lista_achievement = pygame.Rect(
                round(100 * scala_x),
                round(220 * scala_y),
                round(760 * scala_x),
                round(288 * scala_y)
            )

            # Controllo che il mouse si trovi sulla lista
            if area_lista_achievement.collidepoint(
                posizione_mouse_interfaccia
            ):

                # Aggiornamento della posizione di scorrimento
                indice_scroll_achievement -= evento.y

                # Limiti dello scorrimento
                indice_scroll_achievement = max(
                    0,
                    min(
                        indice_scroll_achievement,
                        len(achievement_disponibili) - achievement_visibili
                    )
                )

        # Click sui pulsanti della selezione dell'arma
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:

            if schermata_selezione_arma:

                # Conversione delle coordinate del mouse
                # alle dimensioni originali dell'interfaccia
                posizione_mouse_interfaccia = (
                    round(evento.pos[0] * 960 / larg),
                    round(evento.pos[1] * 640 / alt)
                )

                # Chiusura della schermata
                if rettangolo_chiudi_armi.collidepoint(posizione_mouse_interfaccia):

                    schermata_selezione_arma = False

                # Selezione della prima arma
                elif rettangolo_arma1.collidepoint(posizione_mouse_interfaccia):

                    arma_selezionata = 1
                    # Riproduzione del suono di conferma
                    riproduci_effetto("conferma_interfaccia")
                    texture_giocatore = texture_giocatore_originale
                    schermata_selezione_arma = False

                # Selezione della seconda arma
                elif rettangolo_arma2.collidepoint(posizione_mouse_interfaccia):

                    arma_selezionata = 2
                    # Riproduzione del suono di conferma
                    riproduci_effetto("conferma_interfaccia")
                    texture_giocatore = texture_giocatore2
                    schermata_selezione_arma = False

                # Selezione della terza arma
                elif rettangolo_arma3.collidepoint(posizione_mouse_interfaccia):

                    arma_selezionata = 3
                    # Riproduzione del suono di conferma
                    riproduci_effetto("conferma_interfaccia")
                    texture_giocatore = texture_giocatore3
                    schermata_selezione_arma = False

                # Selezione della quarta arma
                elif rettangolo_arma4.collidepoint(posizione_mouse_interfaccia):

                    arma_selezionata = 4
                    # Riproduzione del suono di conferma
                    riproduci_effetto("conferma_interfaccia")
                    texture_giocatore = texture_giocatore4
                    schermata_selezione_arma = False

                # Selezione della quinta arma
                elif rettangolo_arma5.collidepoint(posizione_mouse_interfaccia):

                    arma_selezionata = 5
                    # Riproduzione del suono di conferma
                    riproduci_effetto("conferma_interfaccia")
                    texture_giocatore = texture_giocatore5
                    schermata_selezione_arma = False

        # Click sui pulsanti della pausa
        if (
            evento.type == pygame.MOUSEBUTTONDOWN
            and evento.button == 1
            and schermata_pausa
        ):

            # Conversione delle coordinate del mouse
            posizione_mouse_interfaccia = (
                round(evento.pos[0] * 960 / larg),
                round(evento.pos[1] * 640 / alt)
            )

            # Schermata delle impostazioni
            if schermata_impostazioni:

                # Pulsante per tornare indietro
                if rettangolo_indietro_impostazioni.collidepoint(
                    posizione_mouse_interfaccia
                ):
                    schermata_impostazioni = False
                    slider_audio_attivo = None

                # Attivazione o disattivazione dei numeri dei danni
                elif rettangolo_toggle_numeri_danno.collidepoint(
                    posizione_mouse_interfaccia
                ):
                    mostra_numeri_danno = not mostra_numeri_danno

                    # Salvataggio della nuova impostazione
                    salva_impostazioni_audio()

                    # Rimozione dei numeri già presenti
                    if not mostra_numeri_danno:
                        numeri_danno.clear()

                else:
                    # Controllo delle tre barre audio
                    for nome_slider, rettangolo_slider in [
                        ("musica", rettangolo_slider_musica),
                        ("effetti", rettangolo_slider_effetti),
                        ("generale", rettangolo_slider_generale)
                    ]:

                        # Controllo del click sulla barra
                        if rettangolo_slider.inflate(0, 30).collidepoint(
                            posizione_mouse_interfaccia
                        ):

                            slider_audio_attivo = nome_slider

                            # Calcolo del volume in percentuale
                            valore_volume = round(
                                (posizione_mouse_interfaccia[0] - rettangolo_slider.left)
                                / rettangolo_slider.width * 100
                            )

                            valore_volume = max(0, min(100, valore_volume))

                            # Aggiornamento del volume selezionato
                            if nome_slider == "musica":
                                volume_musica = valore_volume
                                aggiorna_volume_musica()

                            elif nome_slider == "effetti":
                                volume_effetti = valore_volume
                                aggiorna_volume_effetti()

                            elif nome_slider == "generale":
                                volume_generale = valore_volume
                                aggiorna_volume_musica()
                                aggiorna_volume_effetti()

            # Menu principale della pausa
            else:

                for etichetta, rettangolo in pulsanti_pausa:

                    if rettangolo.collidepoint(posizione_mouse_interfaccia):

                        # Continua la partita
                        if etichetta == "CONTINUA":
                            schermata_pausa = False

                            # Riproduzione del suono della pausa
                            riproduci_effetto("pausa_interfaccia")

                        # Apertura delle impostazioni
                        elif etichetta == "IMPOSTAZIONI":
                            schermata_impostazioni = True

                        # Uscita dal gioco
                        elif etichetta == "ESCI DAL GIOCO":
                            running = False

                        # Uscita dalla run
                        elif etichetta == "ESCI DALLA RUN":

                            # Registrazione della run abbandonata
                            registra_fine_run()

                            # Reset completo e ritorno all'hub
                            azzera_stato_run(ritorno_hub=True)

                            # Interruzione del controllo dei pulsanti
                            break

        # Click sulle carte del level-up
        if (
            evento.type == pygame.MOUSEBUTTONDOWN
            and evento.button == 1
            and schermata_level_up
        ):

            # Conversione delle coordinate del mouse
            posizione_mouse_interfaccia = (
                round(evento.pos[0] * 960 / larg),
                round(evento.pos[1] * 640 / alt)
            )

            # Controllo dei pulsanti REROLL
            for indice, rettangolo in enumerate(rettangoli_reroll):

                if (
                    rettangolo.collidepoint(posizione_mouse_interfaccia)
                    and reroll_rimanenti > 0
                ):

                    # Identificazione delle carte già presenti
                    carte_escluse = [
                        carta["id"] for carta in carte_level_up
                    ]

                    # Sostituzione della sola carta selezionata
                    carte_level_up[indice] = genera_carte_level_up(
                        1,
                        carte_escluse
                    )[0]

                    # Consumo di un reroll
                    reroll_rimanenti -= 1

                    break

            # Controllo delle tre carte
            for indice, rettangolo in enumerate(rettangoli_carte):

                if rettangolo.collidepoint(posizione_mouse_interfaccia):

                    # Memorizzazione della carta scelta
                    carta_scelta = carte_level_up[indice]

                    # Aggiunta del bonus della carta
                    bonus_carte[carta_scelta["id"]] += carta_scelta["valore"]

                    # Applicazione del bonus alla velocità d'attacco
                    if carta_scelta["id"] == "velocita_attacco":

                        moltiplicatore_attacco = (
                            1 + bonus_carte["velocita_attacco"] / 100
                        )

                        intervallo_attacco_pistola = (
                            intervallo_attacco_pistola_base
                            / moltiplicatore_attacco
                        )

                        intervallo_attacco_coltello = (
                            intervallo_attacco_coltello_base
                            / moltiplicatore_attacco
                        )

                    # Applicazione del bonus alla velocità
                    if carta_scelta["id"] == "velocita":

                        velocita = velocita_base * (
                            1 + bonus_carte["velocita"] / 100
                        )

                    # Applicazione del bonus al raggio di raccolta EXP
                    if carta_scelta["id"] == "raggio_exp":

                        raggio_raccolta_exp = (
                            raggio_raccolta_exp_base
                            + bonus_carte["raggio_exp"]
                        )

                    # Applicazione del bonus al danno
                    if carta_scelta["id"] == "danno":

                        moltiplicatore_danno = (
                            1 + bonus_carte["danno"] / 100
                        )

                        danno_pistola = round(
                            danno_pistola_base * moltiplicatore_danno
                        )

                        danno_coltello = round(
                            danno_coltello_base * moltiplicatore_danno
                        )

                    # Applicazione del bonus agli HP massimi
                    if carta_scelta["id"] == "salute_massima":

                        # Memorizzazione degli HP massimi precedenti
                        salute_massima_precedente = salute_massima

                        # Calcolo dei nuovi HP massimi
                        salute_massima = (
                            salute_massima_base
                            + bonus_carte["salute_massima"]
                        )

                        # Recupero degli HP aggiunti
                        salute_giocatore += (
                            salute_massima - salute_massima_precedente
                        )

                    # Applicazione della rigenerazione passiva
                    if carta_scelta["id"] == "rigenerazione":

                        rigenerazione_hp = (
                            0.1 + bonus_carte["rigenerazione"]
                        )

                    # Applicazione della probabilità di colpo critico
                    if carta_scelta["id"] == "critico":

                        probabilita_critico = min(
                            100,
                            bonus_carte["critico"]
                        )

                    # Applicazione della penetrazione dei proiettili
                    if carta_scelta["id"] == "penetrazione":

                        penetrazione_proiettili = (
                            bonus_carte["penetrazione"]
                        )

                    # Applicazione del bonus alla gittata
                    if carta_scelta["id"] == "gittata":

                        # Calcolo del moltiplicatore
                        moltiplicatore_gittata = (
                            1 + bonus_carte["gittata"] / 100
                        )

                        # Aumento della gittata della pistola
                        portata_pistola = (
                            portata_pistola_base
                            * moltiplicatore_gittata
                        )

                        # Aumento della gittata del coltello
                        portata_coltello = (
                            portata_coltello_base
                            * moltiplicatore_gittata
                        )

                    # Applicazione della riduzione del cooldown del dash
                    if carta_scelta["id"] == "cooldown_dash":

                        # Memorizzazione del cooldown precedente
                        cooldown_dash_precedente = cooldown_dash

                        # Calcolo del nuovo cooldown
                        cooldown_dash = max(
                            0.1,
                            cooldown_dash_base * (
                                1 - bonus_carte["cooldown_dash"] / 100
                            )
                        )

                        # Aggiornamento del tempo di ricarica rimanente
                        if cooldown_dash_precedente > 0:

                            tempo_cooldown_dash *= (
                                cooldown_dash / cooldown_dash_precedente
                            )

                    # Chiusura della schermata
                    schermata_level_up = False

                    # Interruzione del controllo delle carte
                    break

        # Trascinamento delle barre audio
        if (
            evento.type == pygame.MOUSEMOTION
            and slider_audio_attivo is not None
            and schermata_pausa
            and schermata_impostazioni
        ):

            # Conversione delle coordinate del mouse
            posizione_mouse_interfaccia = (
                round(evento.pos[0] * 960 / larg),
                round(evento.pos[1] * 640 / alt)
            )

            # Individuazione della barra selezionata
            if slider_audio_attivo == "musica":
                rettangolo_slider = rettangolo_slider_musica

            elif slider_audio_attivo == "effetti":
                rettangolo_slider = rettangolo_slider_effetti

            else:
                rettangolo_slider = rettangolo_slider_generale

            # Calcolo del volume
            valore_volume = round(
                (posizione_mouse_interfaccia[0] - rettangolo_slider.left)
                / rettangolo_slider.width * 100
            )

            valore_volume = max(0, min(100, valore_volume))

            # Aggiornamento del volume
            if slider_audio_attivo == "musica":
                volume_musica = valore_volume
                aggiorna_volume_musica()

            elif slider_audio_attivo == "effetti":
                volume_effetti = valore_volume
                aggiorna_volume_effetti()

            elif slider_audio_attivo == "generale":
                volume_generale = valore_volume
                aggiorna_volume_musica()
                aggiorna_volume_effetti()

        # Rilascio della barra audio
        if evento.type == pygame.MOUSEBUTTONUP and evento.button == 1:

            # Salvataggio dei volumi modificati
            if slider_audio_attivo is not None:
                salva_impostazioni_audio()

            # Fine del trascinamento
            slider_audio_attivo = None

        # Gestione del tasto ESC
        if evento.type == pygame.KEYDOWN:

            if evento.key == pygame.K_ESCAPE:

                # Chiusura delle impostazioni
                if schermata_pausa and schermata_impostazioni:
                    schermata_impostazioni = False

                # Chiusura della schermata delle armi
                elif schermata_selezione_arma:
                    schermata_selezione_arma = False

                # Chiusura della schermata degli achievement
                elif schermata_achievement:
                    schermata_achievement = False

                # Chiusura della schermata delle statistiche
                elif schermata_statistiche:
                    schermata_statistiche = False

                # Apertura o chiusura della pausa
                elif not gioco_terminato:
                    schermata_pausa = not schermata_pausa

                    # Riproduzione del suono della pausa
                    riproduci_effetto("pausa_interfaccia")

        # Click sul pulsante della schermata di sconfitta
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:

            if (
                gioco_terminato
                and rettangolo_pulsante_sconfitta.collidepoint(evento.pos)
            ):

                # Reset completo e ritorno all'hub
                azzera_stato_run(ritorno_hub=True)

        # Interazione con gli oggetti e attivazione del dash
        if (evento.type == pygame.KEYDOWN
            and not schermata_selezione_arma
            and not schermata_pausa
            and not schermata_achievement
            and not schermata_statistiche):

            # Richiesta di attivazione del dash
            if evento.key == pygame.K_SPACE:
                richiesta_dash = True

            if evento.key == pygame.K_e:

                # Interazioni disponibili soltanto nell'hub
                if zona_corrente == "hub":

                    # Controllo della vicinanza alla cassa
                    area_interazione_cassa = cassa_hub.inflate(40, 40)

                    if giocatore.colliderect(area_interazione_cassa):

                        # Apertura della schermata di selezione dell'arma
                        schermata_selezione_arma = True

                        # Riproduzione del suono di selezione
                        riproduci_effetto("selezione_interfaccia")

                        # Blocco immediato del tempo
                        dt = 0

                    # Controllo della vicinanza alla bacheca
                    elif giocatore.colliderect(bacheca_hub.inflate(40, 40)):

                        # Apertura della schermata degli achievement
                        schermata_achievement = True

                        # Blocco immediato del tempo
                        dt = 0

                    # Controllo della vicinanza al computer
                    elif giocatore.colliderect(pc_hub.inflate(40, 40)):

                        # Apertura della schermata delle statistiche
                        schermata_statistiche = True

                        # Riproduzione del suono dell'interazione
                        riproduci_effetto("interazione_ambiente")

                        # Blocco immediato del tempo
                        dt = 0

                    # Controllo della vicinanza al portale
                    elif giocatore.colliderect(portale_hub):

                        # Reset completo dei dati della run precedente
                        azzera_stato_run()

                        # Generazione di un nuovo dungeon casuale
                        genera_nuovo_dungeon()

                        # Ingresso nel dungeon
                        zona_corrente = "dungeon"

                        # Riproduzione del suono del portale
                        riproduci_effetto("portale_ambiente")

                # Interazione con le statue e le fontane nel dungeon
                elif zona_corrente == "dungeon":

                    # Controllo delle statue vicine
                    for statua in statue_chunk:

                        # Identificativo della statua
                        identificativo_statua = id(statua)

                        # Le statue già utilizzate non possono essere riattivate
                        if identificativo_statua in statue_utilizzate:
                            continue

                        # Area in cui è possibile interagire
                        area_interazione_statua = statua.inflate(40, 40)

                        # Controllo della vicinanza del giocatore
                        if giocatore.colliderect(area_interazione_statua):

                            # La statua può essere utilizzata soltanto se manca salute
                            if salute_giocatore < salute_massima:

                                # Recupero della salute
                                salute_giocatore = min(
                                    salute_giocatore + cura_statua,
                                    salute_massima
                                )

                                # Segna la statua come utilizzata
                                statue_utilizzate.add(identificativo_statua)

                                # Una sola statua per pressione del tasto
                                break

                    # Controllo delle fontane vicine
                    for fontana in fontane_chunk:

                        # Identificativo della fontana
                        identificativo_fontana = id(fontana)

                        # Le fontane già utilizzate non possono essere riattivate
                        if identificativo_fontana in fontane_utilizzate:
                            continue

                        # Area in cui è possibile interagire
                        area_interazione_fontana = fontana.inflate(40, 40)

                        # Controllo della vicinanza del giocatore
                        if giocatore.colliderect(area_interazione_fontana):

                            # Segna la fontana come utilizzata
                            fontane_utilizzate.add(identificativo_fontana)

                            # Attivazione o rinnovo del potenziamento
                            tempo_buff_fontana = durata_buff_fontana

                            # Una sola fontana per pressione del tasto
                            break

    # Blocco completo degli aggiornamenti durante la pausa
    if schermata_pausa:

        dt = 0

        # Annullamento di eventuali richieste di dash
        richiesta_dash = False


    # Aggiornamenti del gioco disattivati durante le schermate
    if (
        not schermata_pausa
        and not schermata_level_up
        and not schermata_achievement
        and not schermata_statistiche
        and not schermata_selezione_arma
    ):

        # Stato della camminata del giocatore
        giocatore_in_movimento = False

        # Aggiornamento del tempo delle animazioni
        tempo_animazioni += dt

        # Rigenerazione passiva della salute
        if (
            zona_corrente == "dungeon"
            and not gioco_terminato
            and salute_giocatore > 0
            and rigenerazione_hp > 0
        ):

            salute_giocatore += rigenerazione_hp * dt

            # Impedisce di superare gli HP massimi
            salute_giocatore = min(
                salute_giocatore,
                salute_massima
            )

        # Tasti premuti
        tasti = pygame.key.get_pressed()

        # Movimento del giocatore rispetto allo schermo
        movimento = pygame.Vector2(0, 0)

        # Rilevamento dei tasti premuti
        if tasti[pygame.K_w]:
            movimento.y -= 1

        if tasti[pygame.K_s]:
            movimento.y += 1

        if tasti[pygame.K_a]:
            movimento.x -= 1

        if tasti[pygame.K_d]:
            movimento.x += 1

        # Normalizzazione della velocità diagonale
        if movimento.length() > 0:
            movimento = movimento.normalize()

            # Aggiornamento dell'orientamento del giocatore
            if movimento.x < 0:
                verso_sinistra_giocatore = True

            elif movimento.x > 0:
                verso_sinistra_giocatore = False

        # Conversione della direzione in coordinate del mondo
        movimento_mondo = pygame.Vector2(
            movimento.x * 0.5 + movimento.y,
            -movimento.x * 0.5 + movimento.y
        )

        # Utilizzo della direzione convertita
        movimento = movimento_mondo

        # Aggiornamento del cooldown del dash
        if tempo_cooldown_dash > 0:
            tempo_cooldown_dash -= dt

            if tempo_cooldown_dash < 0:
                tempo_cooldown_dash = 0

        # Aggiornamento della durata del dash
        if tempo_dash > 0:
            tempo_dash -= dt

            if tempo_dash < 0:
                tempo_dash = 0

        # Controllo della richiesta di attivazione del dash
        if richiesta_dash:

            # Il dash parte solo se il giocatore si sta muovendo
            if movimento.length() > 0 and tempo_dash <= 0 and tempo_cooldown_dash <= 0:

                # Memorizzazione della direzione di movimento
                direzione_dash = movimento.copy()

                # Attivazione del dash
                tempo_dash = durata_dash

                # Riproduzione del suono del dash
                riproduci_effetto("dash_giocatore")

                # Attivazione del cooldown
                tempo_cooldown_dash = cooldown_dash

                # Invulnerabilità durante il dash
                tempo_invulnerabilita = max(
                    tempo_invulnerabilita,
                    durata_dash
                )

            # Consumo della richiesta
            richiesta_dash = False

        # Calcolo dello spostamento
        if tempo_dash > 0:

            # Movimento alla velocità del dash
            spostamento = direzione_dash * velocita_dash * dt

        else:

            # Velocità normale del giocatore
            velocita_attuale = velocita

            # Applicazione del potenziamento della fontana
            if tempo_buff_fontana > 0:
                velocita_attuale *= moltiplicatore_velocita_fontana

            # Movimento normale
            spostamento = movimento * velocita_attuale * dt

        # Verifica dello spostamento del giocatore
        giocatore_in_movimento = spostamento.length_squared() > 0

        # Aggiornamento della mappa in base alla zona
        if zona_corrente == "dungeon":

            aggiorna_chunk()

        else:

            # Utilizzo dei alberi dell'hub
            alberi_chunk.clear()
            alberi_chunk.extend(alberi_hub)

            # Nessun oggetto ambientale nell'hub per ora
            statue_chunk.clear()
            fontane_chunk.clear()
            librerie_chunk.clear()

        # Generazione dei nemici speciali
        if zona_corrente == "dungeon" and not gioco_terminato:

            # Primo miniboss al minuto 7
            if tempo_run >= 7 * 60 and not miniboss1_generato:

                miniboss1_generato = genera_nemico_speciale(
                    miniboss1,
                    40,
                    28
                )

            # Secondo miniboss al minuto 14
            if tempo_run >= 14 * 60 and not miniboss2_generato:

                miniboss2_generato = genera_nemico_speciale(
                    miniboss2,
                    40,
                    28
                )

            # Boss finale al minuto 20
            if tempo_run >= 20 * 60 and not boss_generato:

                boss_generato = genera_nemico_speciale(
                    boss,
                    55,
                    40
                )

                # Riproduzione del suono dell'apparizione
                if boss_generato:
                    riproduci_effetto("apparizione_boss")

        # Generazione automatica dei nemici nel dungeon
        if zona_corrente == "dungeon" and len(nemici) < massimo_nemici_attuale:

            timer_generazione_nemici += dt

            if timer_generazione_nemici >= intervallo_generazione_nemici_attuale:

                genera_nemico()

                timer_generazione_nemici = 0

        # Generazione automatica dei nemici ranged nel dungeon
        if zona_corrente == "dungeon" and len(nemici_ranged) < massimo_nemici_ranged_attuale:

            timer_generazione_ranged += dt

            if timer_generazione_ranged >= intervallo_generazione_ranged_attuale:

                genera_nemico_ranged()

                timer_generazione_ranged = 0

        # Registrazione automatica della fine della run
        if gioco_terminato and zona_corrente == "dungeon":
            registra_fine_run()

        # Schermata di fine run
        if gioco_terminato:

            # Oscuramento dello schermo
            schermo.fill((12, 14, 22))

            # Fattore di ridimensionamento dell'interfaccia
            scala_ui = min(scala_x, scala_y)

            # Pannello principale
            rettangolo_pannello = pygame.Rect(
                round(130 * scala_x),
                round(45 * scala_y),
                round(700 * scala_x),
                round(550 * scala_y)
            )

            pygame.draw.rect(
                schermo,
                (30, 34, 46),
                rettangolo_pannello,
                border_radius=16
            )

            pygame.draw.rect(
                schermo,
                (100, 110, 135),
                rettangolo_pannello,
                round(2 * scala_ui),
                border_radius=16
            )

            # Titolo in base all'esito della run
            if gioco_vinto:
                testo_titolo = "VITTORIA"
                colore_titolo = (80, 220, 100)

            else:
                testo_titolo = "SEI MORTO"
                colore_titolo = (220, 75, 75)

            font_titolo = pygame.font.SysFont(
                "arial",
                round(48 * scala_ui),
                bold=True
            )

            superficie_titolo = font_titolo.render(
                testo_titolo,
                True,
                colore_titolo
            )

            schermo.blit(
                superficie_titolo,
                superficie_titolo.get_rect(
                    center=(larg // 2, round(105 * scala_y))
                )
            )

            # Titolo della sezione
            font_sottotitolo = pygame.font.SysFont(
                "arial",
                round(23 * scala_ui),
                bold=True
            )

            superficie_sottotitolo = font_sottotitolo.render(
                "RIEPILOGO DELLA RUN",
                True,
                (210, 215, 230)
            )

            schermo.blit(
                superficie_sottotitolo,
                superficie_sottotitolo.get_rect(
                    center=(larg // 2, round(165 * scala_y))
                )
            )

            # Conversione della durata in ore, minuti e secondi
            durata = riepilogo_run["durata"]

            ore = durata // 3600
            minuti = (durata % 3600) // 60
            secondi = durata % 60

            durata_visualizzata = f"{ore:02}:{minuti:02}:{secondi:02}"

            # Elenco dei dati della run
            dati_riepilogo = [
                ("Durata", durata_visualizzata),
                ("Nemici eliminati", str(riepilogo_run["uccisioni"])),
                ("Livello raggiunto", str(riepilogo_run["livello"]))
            ]

            # Font delle statistiche
            font_nome = pygame.font.SysFont(
                "arial",
                round(20 * scala_ui)
            )

            font_valore = pygame.font.SysFont(
                "arial",
                round(21 * scala_ui),
                bold=True
            )

            # Disegno delle statistiche
            for indice, (nome, valore) in enumerate(dati_riepilogo):

                posizione_y = 205 + indice * 55

                rettangolo_riga = pygame.Rect(
                    round(180 * scala_x),
                    round(posizione_y * scala_y),
                    round(600 * scala_x),
                    round(43 * scala_y)
                )

                pygame.draw.rect(
                    schermo,
                    (45, 50, 65),
                    rettangolo_riga,
                    border_radius=7
                )

                # Nome della statistica
                superficie_nome = font_nome.render(
                    nome,
                    True,
                    (225, 225, 235)
                )

                schermo.blit(
                    superficie_nome,
                    superficie_nome.get_rect(
                        midleft=(
                            round(200 * scala_x),
                            rettangolo_riga.centery
                        )
                    )
                )

                # Valore della statistica
                colore_valore = (120, 200, 230)

                if valore == "Sì":
                    colore_valore = (100, 220, 120)

                elif valore == "No":
                    colore_valore = (220, 100, 100)

                superficie_valore = font_valore.render(
                    valore,
                    True,
                    colore_valore
                )

                schermo.blit(
                    superficie_valore,
                    superficie_valore.get_rect(
                        midright=(
                            round(760 * scala_x),
                            rettangolo_riga.centery
                        )
                    )
                )

            # Controllo del passaggio del mouse sul pulsante
            mouse_sopra_pulsante = rettangolo_pulsante_sconfitta.collidepoint(
                pygame.mouse.get_pos()
            )

            if mouse_sopra_pulsante:
                colore_pulsante = (90, 90, 90)
            else:
                colore_pulsante = (50, 50, 50)

            # Disegno del pulsante
            pygame.draw.rect(
                schermo,
                colore_pulsante,
                rettangolo_pulsante_sconfitta,
                border_radius=8
            )

            pygame.draw.rect(
                schermo,
                (220, 220, 220),
                rettangolo_pulsante_sconfitta,
                2,
                border_radius=8
            )

            # Testo del pulsante
            testo_pulsante = font_pulsante_sconfitta.render(
                "CONTINUA",
                True,
                (255, 255, 255)
            )

            rettangolo_testo_pulsante = testo_pulsante.get_rect(
                center=rettangolo_pulsante_sconfitta.center
            )

            schermo.blit(
                testo_pulsante,
                rettangolo_testo_pulsante
            )

            pygame.display.flip()

            continue

        # Movimento orizzontale
        posizione_giocatore.x += spostamento.x
        giocatore.x = round(posizione_giocatore.x)

        # Controllo collisioni orizzontali
        for albero in (
            collisioni_perimetro_hub
            if zona_corrente == "hub"
            else alberi_chunk
        ):
            if giocatore.colliderect(albero):
                if spostamento.x > 0:
                    giocatore.right = albero.left
                elif spostamento.x < 0:
                    giocatore.left = albero.right

                posizione_giocatore.x = giocatore.x

        # Controllo collisioni orizzontali con le statue
        for statua in statue_chunk:
            if giocatore.colliderect(statua):
                if spostamento.x > 0:
                    giocatore.right = statua.left
                elif spostamento.x < 0:
                    giocatore.left = statua.right

                posizione_giocatore.x = giocatore.x

        # Controllo collisioni orizzontali con le fontane
        for fontana in fontane_chunk:
            if giocatore.colliderect(fontana):
                if spostamento.x > 0:
                    giocatore.right = fontana.left
                elif spostamento.x < 0:
                    giocatore.left = fontana.right

                posizione_giocatore.x = giocatore.x

        # Controllo collisioni orizzontali con le librerie
        for libreria in librerie_chunk:
            if giocatore.colliderect(libreria):
                if spostamento.x > 0:
                    giocatore.right = libreria.left
                elif spostamento.x < 0:
                    giocatore.left = libreria.right

                posizione_giocatore.x = giocatore.x

        # Controllo collisioni orizzontali con la bacheca
        if zona_corrente == "hub" and giocatore.colliderect(bacheca_hub):

            if spostamento.x > 0:
                giocatore.right = bacheca_hub.left
            elif spostamento.x < 0:
                giocatore.left = bacheca_hub.right

            posizione_giocatore.x = giocatore.x

        # Controllo collisioni orizzontali con il computer
        if zona_corrente == "hub" and giocatore.colliderect(pc_hub):

            if spostamento.x > 0:
                giocatore.right = pc_hub.left
            elif spostamento.x < 0:
                giocatore.left = pc_hub.right

            posizione_giocatore.x = giocatore.x

        # Movimento verticale
        posizione_giocatore.y += spostamento.y
        giocatore.y = round(posizione_giocatore.y)

        # Controllo collisioni verticali
        for albero in (
            collisioni_perimetro_hub
            if zona_corrente == "hub"
            else alberi_chunk
        ):
            if giocatore.colliderect(albero):
                if spostamento.y > 0:
                    giocatore.bottom = albero.top
                elif spostamento.y < 0:
                    giocatore.top = albero.bottom

                posizione_giocatore.y = giocatore.y

        # Controllo collisioni verticali con le statue
        for statua in statue_chunk:
            if giocatore.colliderect(statua):
                if spostamento.y > 0:
                    giocatore.bottom = statua.top
                elif spostamento.y < 0:
                    giocatore.top = statua.bottom

                posizione_giocatore.y = giocatore.y

        # Controllo collisioni verticali con le fontane
        for fontana in fontane_chunk:
            if giocatore.colliderect(fontana):
                if spostamento.y > 0:
                    giocatore.bottom = fontana.top
                elif spostamento.y < 0:
                    giocatore.top = fontana.bottom

                posizione_giocatore.y = giocatore.y

        # Controllo collisioni verticali con le librerie
        for libreria in librerie_chunk:
            if giocatore.colliderect(libreria):
                if spostamento.y > 0:
                    giocatore.bottom = libreria.top
                elif spostamento.y < 0:
                    giocatore.top = libreria.bottom

                posizione_giocatore.y = giocatore.y

        # Controllo collisioni verticali con la bacheca
        if zona_corrente == "hub" and giocatore.colliderect(bacheca_hub):

            if spostamento.y > 0:
                giocatore.bottom = bacheca_hub.top
            elif spostamento.y < 0:
                giocatore.top = bacheca_hub.bottom

            posizione_giocatore.y = giocatore.y

        # Controllo collisioni verticali con il computer
        if zona_corrente == "hub" and giocatore.colliderect(pc_hub):

            if spostamento.y > 0:
                giocatore.bottom = pc_hub.top
            elif spostamento.y < 0:
                giocatore.top = pc_hub.bottom

            posizione_giocatore.y = giocatore.y

        # Aggiornamento posizione giocatore
        posizione_giocatore.update(giocatore.x, giocatore.y)

        # Aggiornamento del timer della pistola
        if timer_attacco_pistola > 0:
            timer_attacco_pistola -= dt

            if timer_attacco_pistola < 0:
                timer_attacco_pistola = 0

        # Attacco automatico della pistola
        if (zona_corrente == "dungeon"
            and not gioco_terminato
            and not schermata_selezione_arma
            and arma_selezionata == 1):

            # Controllo del cooldown
            if timer_attacco_pistola <= 0:

                # Ricerca del nemico più vicino entro 350 pixel
                bersaglio = trova_nemico_piu_vicino(portata_pistola)

                # Controllo del bersaglio
                if bersaglio is not None:

                    # Calcolo della direzione del proiettile
                    direzione_proiettile = pygame.Vector2(
                        bersaglio.centerx - giocatore.centerx,
                        bersaglio.centery - giocatore.centery
                    )

                    # Calcolo della posizione orizzontale del bersaglio sullo schermo
                    differenza_orizzontale = (
                        (bersaglio.centerx - giocatore.centerx)
                        - (bersaglio.centery - giocatore.centery)
                    )

                    # Memorizzazione della direzione dello sparo
                    if differenza_orizzontale < 0:
                        verso_sinistra_attacco_pistola = True

                    elif differenza_orizzontale > 0:
                        verso_sinistra_attacco_pistola = False

                    # Controllo che la direzione sia valida
                    if direzione_proiettile.length_squared() > 0:

                        direzione_proiettile = direzione_proiettile.normalize()

                        # Creazione del proiettile
                        proiettili_giocatore.append({
                        "posizione": pygame.Vector2(giocatore.center),
                        "texture": texture_proiettile_pistola,
                        "direzione": direzione_proiettile,
                        "danno": danno_pistola,
                        "velocita": velocita_proiettile_pistola,
                        "portata": portata_pistola,
                        "distanza": 0,
                        "nemici_colpiti": []
                    })

                        # Riproduzione del suono della pistola
                        riproduci_effetto("pistola_arma1")

                        # Attivazione del cooldown
                        timer_attacco_pistola = intervallo_attacco_pistola


        # Aggiornamento del timer del coltello
        if timer_attacco_coltello > 0:
            timer_attacco_coltello -= dt

            if timer_attacco_coltello < 0:
                timer_attacco_coltello = 0

        # Aggiornamento dell'animazione del coltello
        if tempo_animazione_coltello > 0:
            tempo_animazione_coltello = max(
                0,
                tempo_animazione_coltello - dt
            )

        # Aggiornamento dell'animazione della katana
        if tempo_animazione_katana > 0:
            tempo_animazione_katana = max(
                0,
                tempo_animazione_katana - dt
            )

        # Aggiornamento dell'animazione della kusarigama
        if tempo_animazione_kusarigama > 0:
            tempo_animazione_kusarigama = max(
                0,
                tempo_animazione_kusarigama - dt
            )

        # Attacco automatico del coltello
        if (zona_corrente == "dungeon"
            and not gioco_terminato
            and not schermata_selezione_arma
            and arma_selezionata == 1):

            # Controllo del cooldown
            if timer_attacco_coltello <= 0:

                # Ricerca del nemico più vicino
                bersaglio = trova_nemico_piu_vicino(portata_coltello)

                # Controllo del bersaglio
                if bersaglio is not None:

                    # Calcolo della direzione dal giocatore al nemico
                    direzione_attacco_coltello = pygame.Vector2(
                        bersaglio.centerx - giocatore.centerx,
                        bersaglio.centery - giocatore.centery
                    )

                    # Normalizzazione della direzione
                    if direzione_attacco_coltello.length_squared() > 0:

                        direzione_attacco_coltello = direzione_attacco_coltello.normalize()

                        # Avvio dell'animazione
                        tempo_animazione_coltello = durata_animazione_coltello

                        # Memorizzazione dei parametri dell'attacco
                        portata_animazione_coltello = portata_coltello
                        ampiezza_animazione_coltello = ampiezza_attacco_coltello

                        # Riproduzione del suono del coltello
                        riproduci_effetto("coltello_arma1")

                        # Unione di tutte le liste dei nemici
                        tutti_nemici = (
                            nemici
                            + nemici_ranged
                            + miniboss1
                            + miniboss2
                            + boss
                        )

                        # Controllo di tutti i nemici nell'area
                        for nemico in tutti_nemici:

                            # Verifica se il nemico viene raggiunto dal coltello
                            if nemico_nell_area_coltello(
                                nemico,
                                direzione_attacco_coltello
                            ):

                                # Infligge danno al nemico
                                infliggi_danno_nemico(
                                    nemico,
                                    danno_coltello
                                )

                        # Attivazione del cooldown
                        timer_attacco_coltello = intervallo_attacco_coltello

        # Aggiornamento del timer della katana
        if timer_attacco_katana > 0:
            timer_attacco_katana = max(0, timer_attacco_katana - dt)

        # Attacco automatico della katana
        if (zona_corrente == "dungeon"
            and not gioco_terminato
            and not schermata_selezione_arma
            and arma_selezionata == 2):

            # Controllo del cooldown
            if timer_attacco_katana <= 0:

                # Ricerca del nemico più vicino
                bersaglio = trova_nemico_piu_vicino(portata_katana)

                if bersaglio is not None:

                    # Calcolo della direzione dell'attacco
                    direzione_attacco_katana = pygame.Vector2(
                        bersaglio.centerx - giocatore.centerx,
                        bersaglio.centery - giocatore.centery
                    )

                    if direzione_attacco_katana.length_squared() > 0:

                        direzione_attacco_katana = direzione_attacco_katana.normalize()

                        # Avvio dell'animazione
                        tempo_animazione_katana = durata_animazione_katana

                        # Memorizzazione dei parametri dell'attacco della katana
                        portata_animazione_katana = portata_katana
                        ampiezza_animazione_katana = math.radians(70)

                        # Unione di tutte le liste dei nemici
                        tutti_nemici = (
                            nemici
                            + nemici_ranged
                            + miniboss1
                            + miniboss2
                            + boss
                        )

                        # Controllo dei nemici raggiunti dalla katana
                        for nemico in tutti_nemici:

                            if nemico_nell_area_katana(
                                nemico,
                                direzione_attacco_katana,
                                portata_katana,
                                math.radians(70)
                            ):

                                # Infligge danno al nemico
                                infliggi_danno_nemico(
                                    nemico,
                                    danno_katana
                                )

                        # Attivazione del cooldown
                        timer_attacco_katana = intervallo_attacco_katana

        # Aggiornamento del timer dello scettro
        if timer_attacco_scettro > 0:
            timer_attacco_scettro = max(0, timer_attacco_scettro - dt)

        # Attacco automatico dello scettro
        if (zona_corrente == "dungeon"
            and not gioco_terminato
            and not schermata_selezione_arma
            and arma_selezionata == 3):

            # Controllo del cooldown
            if timer_attacco_scettro <= 0:

                # Ricerca del nemico più vicino
                bersaglio = trova_nemico_piu_vicino(portata_scettro)

                if bersaglio is not None:

                    # Calcolo della direzione del proiettile
                    direzione_proiettile = pygame.Vector2(
                        bersaglio.centerx - giocatore.centerx,
                        bersaglio.centery - giocatore.centery
                    )

                    if direzione_proiettile.length_squared() > 0:

                        direzione_proiettile = direzione_proiettile.normalize()

                        # Creazione del proiettile dello scettro
                        proiettili_giocatore.append({
                            "posizione": pygame.Vector2(giocatore.center),
                            "texture": texture_proiettile_scettro,
                            "direzione": direzione_proiettile,
                            "danno": danno_scettro,
                            "velocita": velocita_proiettile_scettro,
                            "portata": portata_scettro,
                            "distanza": 0,
                            "nemici_colpiti": []
                        })

                        # Attivazione del cooldown
                        timer_attacco_scettro = intervallo_attacco_scettro

        # Aggiornamento del timer della kusarigama
        if timer_attacco_kusarigama > 0:
            timer_attacco_kusarigama = max(0, timer_attacco_kusarigama - dt)

        # Attacco automatico della kusarigama
        if (zona_corrente == "dungeon"
            and not gioco_terminato
            and not schermata_selezione_arma
            and arma_selezionata == 4):

            # Controllo del cooldown
            if timer_attacco_kusarigama <= 0:

                # Ricerca del nemico più vicino
                bersaglio = trova_nemico_piu_vicino(
                    portata_kusarigama_lontana
                )

                if bersaglio is not None:

                    # Calcolo della direzione dell'attacco
                    direzione_attacco_kusarigama = pygame.Vector2(
                        bersaglio.centerx - giocatore.centerx,
                        bersaglio.centery - giocatore.centery
                    )

                    if direzione_attacco_kusarigama.length_squared() > 0:

                        direzione_attacco_kusarigama = direzione_attacco_kusarigama.normalize()

                        # Avvio dell'animazione
                        tempo_animazione_kusarigama = durata_animazione_kusarigama

                        # Memorizzazione dei parametri dell'attacco della kusarigama
                        if math.dist(giocatore.center, bersaglio.center) <= portata_kusarigama_vicina:

                            portata_animazione_kusarigama = portata_kusarigama_vicina
                            ampiezza_animazione_kusarigama = ampiezza_attacco_kusarigama

                        else:

                            portata_animazione_kusarigama = portata_kusarigama_lontana
                            ampiezza_animazione_kusarigama = ampiezza_kusarigama_lontana

                        # Unione di tutte le liste dei nemici
                        tutti_nemici = (
                            nemici
                            + nemici_ranged
                            + miniboss1
                            + miniboss2
                            + boss
                        )

                        # Determinazione della distanza del bersaglio
                        distanza_bersaglio = math.dist(
                            giocatore.center,
                            bersaglio.center
                        )

                        # Attacco ravvicinato
                        if distanza_bersaglio <= portata_kusarigama_vicina:

                            # Controllo dei nemici raggiunti
                            for nemico in tutti_nemici:

                                if nemico_nell_area_kusarigama(
                                    nemico,
                                    direzione_attacco_kusarigama,
                                    portata_kusarigama_vicina,
                                    ampiezza_attacco_kusarigama
                                ):

                                    # Infligge danno
                                    infliggi_danno_nemico(
                                        nemico,
                                        danno_kusarigama
                                    )

                        # Attacco a distanza: cono molto stretto
                        else:

                            # Controllo dei nemici raggiunti
                            for nemico in tutti_nemici:

                                if nemico_nell_area_kusarigama(
                                    nemico,
                                    direzione_attacco_kusarigama,
                                    portata_kusarigama_lontana,
                                    ampiezza_kusarigama_lontana
                                ):

                                    # Infligge danno
                                    infliggi_danno_nemico(
                                        nemico,
                                        danno_kusarigama
                                    )

                        # Attivazione del cooldown
                        timer_attacco_kusarigama = intervallo_attacco_kusarigama

        # Aggiornamento del timer della balestra
        if timer_attacco_balestra > 0:
            timer_attacco_balestra = max(0, timer_attacco_balestra - dt)

        # Attacco automatico della balestra
        if (zona_corrente == "dungeon"
            and not gioco_terminato
            and not schermata_selezione_arma
            and arma_selezionata == 5):

            # Controllo del cooldown
            if timer_attacco_balestra <= 0:

                # Ricerca del nemico più vicino
                bersaglio = trova_nemico_piu_vicino(portata_balestra)

                if bersaglio is not None:

                    # Calcolo della direzione del proiettile
                    direzione_proiettile = pygame.Vector2(
                        bersaglio.centerx - giocatore.centerx,
                        bersaglio.centery - giocatore.centery
                    )

                    if direzione_proiettile.length_squared() > 0:

                        direzione_proiettile = direzione_proiettile.normalize()

                        # Creazione del proiettile della balestra
                        proiettili_giocatore.append({
                            "posizione": pygame.Vector2(giocatore.center),
                            "texture": texture_proiettile_balestra,
                            "direzione": direzione_proiettile,
                            "danno": danno_balestra,
                            "velocita": velocita_proiettile_balestra,
                            "portata": portata_balestra,
                            "distanza": 0,
                            "nemici_colpiti": []
                        })

                        # Attivazione del cooldown
                        timer_attacco_balestra = intervallo_attacco_balestra

        # Movimento dei nemici
        if zona_corrente == "dungeon":

            for nemico in nemici:

                # Ostacoli che i nemici non possono attraversare
                ostacoli_nemici = (
                    alberi_chunk + statue_chunk + fontane_chunk + librerie_chunk + [giocatore]
                )

                # Aggiunta degli altri nemici agli ostacoli
                ostacoli_nemici += [
                    altro for altro in nemici if altro is not nemico
                ]

                # Direzione verso il giocatore
                direzione = pygame.Vector2(
                    giocatore.centerx - nemico.centerx,
                    giocatore.centery - nemico.centery
                )

                # Distanza dal giocatore
                distanza_giocatore = direzione.length()

                # Identificativo del nemico
                identificativo_nemico = id(nemico)

                # Recupero del timer di attacco
                timer_attacco = timer_attacchi_nemici.get(identificativo_nemico, 0)

                # Aggiornamento del timer
                if timer_attacco > 0:
                    timer_attacco -= dt

                    if timer_attacco < 0:
                        timer_attacco = 0

                # Controllo di un eventuale attacco in preparazione
                preparazione = attacchi_in_preparazione_nemici.get(
                    identificativo_nemico
                )

                if preparazione is not None:

                    # Aggiornamento del tempo di preparazione
                    preparazione["timer"] -= dt

                    # Controllo della fine della preparazione
                    if preparazione["timer"] <= 0:

                        # Riproduzione del suono dell'attacco melee
                        riproduci_effetto("attacco_melee_nemico")

                        # Controllo se il giocatore si trova nell'area colpita
                        if giocatore_nell_area_attacco(
                            nemico,
                            preparazione["direzione"]
                        ):

                            # Infligge danno al giocatore
                            subisci_danno(danno_nemico_attuale)

                        # Fine della preparazione
                        attacchi_in_preparazione_nemici.pop(
                            identificativo_nemico
                        )

                        # Attivazione del cooldown
                        timer_attacco = intervallo_attacco_nemico

                else:

                    # Inizio della preparazione quando il giocatore è vicino
                    if (
                        distanza_giocatore <= portata_attacco_nemico
                        and timer_attacco <= 0
                        and direzione.length_squared() > 0
                    ):

                        # Memorizzazione della direzione dell'attacco
                        direzione_attacco = direzione.normalize()

                        # Avvio della preparazione
                        attacchi_in_preparazione_nemici[identificativo_nemico] = {
                            "timer": durata_preparazione_attacco_nemico,
                            "direzione": direzione_attacco
                        }

                # Salvataggio del timer
                timer_attacchi_nemici[identificativo_nemico] = timer_attacco

                # Movimento solo se il giocatore è fuori portata
                # e il nemico non sta preparando un attacco
                if (
                    distanza_giocatore > portata_attacco_nemico
                    and identificativo_nemico not in attacchi_in_preparazione_nemici
                ):

                    # Normalizzazione della direzione
                    if direzione.length() > 0:
                        direzione = direzione.normalize()

                    # Scelta della direzione per aggirare gli ostacoli
                    direzione = scegli_direzione_nemico(
                        nemico,
                        direzione,
                        ostacoli_nemici
                    )

                    # Calcolo dello spostamento
                    spostamento_nemico = direzione * velocita_nemico_attuale * dt

                else:
                    spostamento_nemico = pygame.Vector2(0, 0)

                # Movimento orizzontale
                nemico.x += round(spostamento_nemico.x)

                for ostacolo in ostacoli_nemici:
                    if nemico.colliderect(ostacolo):
                        nemico.x -= round(spostamento_nemico.x)
                        break

                # Movimento verticale
                nemico.y += round(spostamento_nemico.y)

                for ostacolo in ostacoli_nemici:
                    if nemico.colliderect(ostacolo):
                        nemico.y -= round(spostamento_nemico.y)
                        break

        # Movimento dei nemici ranged
        if zona_corrente == "dungeon":

            for nemico in nemici_ranged:

                # Ostacoli che i nemici ranged non possono attraversare
                ostacoli_ranged = (
                    alberi_chunk + statue_chunk + fontane_chunk + librerie_chunk
                    + [giocatore] + nemici
                )

                # Aggiunta degli altri nemici ranged agli ostacoli
                ostacoli_ranged += [
                    altro for altro in nemici_ranged if altro is not nemico
                ]

                # Direzione verso il giocatore
                direzione = pygame.Vector2(
                    giocatore.centerx - nemico.centerx,
                    giocatore.centery - nemico.centery
                )

                # Distanza dal giocatore
                distanza_giocatore = direzione.length()

                # Recupero del timer di attacco
                identificativo_nemico = id(nemico)
                timer_attacco = timer_attacchi_ranged.get(identificativo_nemico, 0)

                # Aggiornamento del timer
                if timer_attacco > 0:
                    timer_attacco -= dt

                    if timer_attacco < 0:
                        timer_attacco = 0

                # Controllo di un eventuale attacco ranged in preparazione
                preparazione = attacchi_ranged_in_preparazione.get(
                    identificativo_nemico
                )

                if preparazione is not None:

                    # Aggiornamento del tempo di preparazione
                    preparazione["timer"] -= dt

                    # Controllo della fine della preparazione
                    if preparazione["timer"] <= 0:

                        # Riproduzione del suono dell'attacco ranged
                        riproduci_effetto("attacco_ranged_nemico")

                        # Creazione del proiettile nella direzione memorizzata
                        proiettili_ranged.append({
                            "posizione": pygame.Vector2(nemico.center),
                            "direzione": preparazione["direzione"],
                            "distanza": 0
                        })

                        # Fine della preparazione
                        attacchi_ranged_in_preparazione.pop(
                            identificativo_nemico
                        )

                        # Attivazione del cooldown
                        timer_attacco = intervallo_attacco_ranged

                else:

                    # Inizio della preparazione quando il giocatore è a portata
                    if (
                        distanza_giocatore <= portata_proiettile_ranged
                        and timer_attacco <= 0
                        and direzione.length_squared() > 0
                    ):

                        # Memorizzazione della direzione del proiettile
                        direzione_proiettile = direzione.normalize()

                        # Avvio della preparazione
                        attacchi_ranged_in_preparazione[identificativo_nemico] = {
                            "timer": durata_preparazione_attacco_ranged,
                            "direzione": direzione_proiettile
                        }

                # Salvataggio del timer
                timer_attacchi_ranged[identificativo_nemico] = timer_attacco

                # Movimento solo se il giocatore è oltre 250 pixel
                if (
                    distanza_giocatore > 250
                    and identificativo_nemico not in attacchi_ranged_in_preparazione
                ):

                    # Normalizzazione della direzione
                    if direzione.length() > 0:
                        direzione = direzione.normalize()

                    # Scelta della direzione per aggirare gli ostacoli
                    direzione = scegli_direzione_nemico(
                        nemico,
                        direzione,
                        ostacoli_ranged
                    )

                    # Calcolo dello spostamento
                    spostamento_nemico = direzione * velocita_nemico_ranged_attuale * dt

                else:
                    spostamento_nemico = pygame.Vector2(0, 0)

                # Movimento orizzontale
                nemico.x += round(spostamento_nemico.x)

                for ostacolo in ostacoli_ranged:
                    if nemico.colliderect(ostacolo):
                        nemico.x -= round(spostamento_nemico.x)
                        break

                # Movimento verticale
                nemico.y += round(spostamento_nemico.y)

                for ostacolo in ostacoli_ranged:
                    if nemico.colliderect(ostacolo):
                        nemico.y -= round(spostamento_nemico.y)
                        break

        # Movimento dei miniboss e del boss
        if zona_corrente == "dungeon":

            muovi_nemici_speciali(dt)


        # Movimento dei proiettili del giocatore
        proiettili_giocatore_da_rimuovere = []

        for proiettile in proiettili_giocatore:

            # Calcolo dello spostamento
            spostamento_proiettile = (
                proiettile["direzione"] * proiettile["velocita"] * dt
            )

            # Aggiornamento della posizione
            proiettile["posizione"] += spostamento_proiettile

            # Aggiornamento della distanza percorsa
            proiettile["distanza"] += spostamento_proiettile.length()

            # Rettangolo per il controllo delle collisioni
            rettangolo_proiettile = pygame.Rect(
                round(proiettile["posizione"].x) - 6,
                round(proiettile["posizione"].y) - 6,
                12,
                12
            )

            # Controllo della collisione con alberi e oggetti
            ostacoli_proiettili = (
                alberi_chunk + statue_chunk + fontane_chunk + librerie_chunk
            )

            if any(
                rettangolo_proiettile.colliderect(ostacolo)
                for ostacolo in ostacoli_proiettili
            ):

                proiettili_giocatore_da_rimuovere.append(proiettile)

            else:

                # Ricerca della collisione con i nemici
                tutti_nemici = (
                    nemici + nemici_ranged + miniboss1 + miniboss2 + boss
                )

                for nemico in tutti_nemici:

                    # Identificativo del nemico
                    identificativo = id(nemico)

                    # Controllo della collisione
                    if (
                        rettangolo_proiettile.colliderect(nemico)
                        and identificativo not in proiettile["nemici_colpiti"]
                    ):

                        # Infligge danno al nemico
                        infliggi_danno_nemico(
                            nemico,
                            proiettile["danno"]
                        )

                        # Memorizza il nemico già colpito
                        proiettile["nemici_colpiti"].append(identificativo)

                        # Controllo della penetrazione
                        if (
                            len(proiettile["nemici_colpiti"])
                            > penetrazione_proiettili
                        ):

                            # Segna il proiettile per la rimozione
                            proiettili_giocatore_da_rimuovere.append(proiettile)

                            break

            # Controllo della portata massima
            if proiettile["distanza"] >= proiettile["portata"]:
                if proiettile not in proiettili_giocatore_da_rimuovere:
                    proiettili_giocatore_da_rimuovere.append(proiettile)

        # Rimozione dei proiettili terminati
        for proiettile in proiettili_giocatore_da_rimuovere:
            proiettili_giocatore.remove(proiettile)


        # Movimento dei proiettili ranged
        proiettili_da_rimuovere = []

        for proiettile in proiettili_ranged:

            # Calcolo dello spostamento
            spostamento_proiettile = (
                proiettile["direzione"] * velocita_proiettile_ranged * dt
            )

            # Aggiornamento della posizione
            proiettile["posizione"] += spostamento_proiettile

            # Aggiornamento della distanza percorsa
            proiettile["distanza"] += spostamento_proiettile.length()

            # Rettangolo per il controllo delle collisioni
            rettangolo_proiettile = pygame.Rect(
                round(proiettile["posizione"].x) - 6,
                round(proiettile["posizione"].y) - 6,
                12,
                12
            )

            # Controllo della collisione con alberi e oggetti
            ostacoli_proiettili = (
                alberi_chunk + statue_chunk + fontane_chunk + librerie_chunk
            )

            if any(
                rettangolo_proiettile.colliderect(ostacolo)
                for ostacolo in ostacoli_proiettili
            ):

                proiettili_da_rimuovere.append(proiettile)

            # Controllo della collisione con il giocatore
            elif rettangolo_proiettile.colliderect(giocatore):

                subisci_danno(danno_proiettile_ranged_attuale)
                proiettili_da_rimuovere.append(proiettile)

            # Controllo della portata massima
            elif proiettile["distanza"] >= portata_proiettile_ranged:

                proiettili_da_rimuovere.append(proiettile)

        # Rimozione dei proiettili terminati
        for proiettile in proiettili_da_rimuovere:
            proiettili_ranged.remove(proiettile)

        # Raccolta delle calamite e delle sfere di esperienza
        if zona_corrente == "dungeon" and not gioco_terminato:

            # Posizione centrale del giocatore
            posizione_centro_giocatore = pygame.Vector2(
                giocatore.center
            )

            # Controllo di tutte le calamite presenti
            for calamita in calamite[:]:

                # Calcolo della distanza dal giocatore
                distanza_calamita = posizione_centro_giocatore.distance_to(
                    calamita["posizione"]
                )

                # Controllo della raccolta della calamita
                if distanza_calamita <= raggio_raccolta_exp:

                    # Rimozione della calamita raccolta
                    calamite.remove(calamita)

                    # Conteggio permanente delle calamite raccolte
                    calamite_raccolte = incrementa_statistica(
                        "calamite_raccolte"
                    )

                    # Controllo degli achievement
                    if calamite_raccolte >= 1:
                        sblocca_achievement("una_calamita_tira_laltra")

                    if calamite_raccolte >= 10:
                        sblocca_achievement("magnetismo")

                    if calamite_raccolte >= 50:
                        sblocca_achievement("attrazione_fatale")

                    # Attivazione dell'effetto
                    calamita_attiva = True

            # Controllo di tutte le pozioni presenti
            for pozione in pozioni[:]:

                # Calcolo della distanza dal giocatore
                distanza_pozione = posizione_centro_giocatore.distance_to(
                    pozione["posizione"]
                )

                # Controllo della raccolta della pozione
                if distanza_pozione <= raggio_raccolta_exp:

                    # Rimozione della pozione raccolta
                    pozioni.remove(pozione)

                    # Cura di 30 HP
                    salute_giocatore = min(
                        salute_giocatore + 30,
                        salute_massima
                    )

                    # Conteggio permanente delle pozioni raccolte
                    pozioni_raccolte = incrementa_statistica(
                        "pozioni_raccolte"
                    )

                    # Controllo degli achievement delle pozioni
                    if pozioni_raccolte >= 1:
                        sblocca_achievement("prima_pozione")

                    if pozioni_raccolte >= 10:
                        sblocca_achievement("scorta_medica")

                    if pozioni_raccolte >= 50:
                        sblocca_achievement("alchimista")

            # Controllo di tutte le sfere EXP presenti
            for sfera in sfere_exp[:]:

                # Attrazione delle sfere verso il giocatore
                if calamita_attiva:

                    # Direzione verso il giocatore
                    direzione_exp = (
                        posizione_centro_giocatore - sfera["posizione"]
                    )

                    # Distanza dal giocatore
                    distanza_exp = direzione_exp.length()

                    # Movimento della sfera
                    if distanza_exp > 0:

                        # Calcolo dello spostamento
                        spostamento_exp = min(
                            velocita_attrazione_exp * dt,
                            distanza_exp
                        )

                        # Aggiornamento della posizione
                        sfera["posizione"] += (
                            direzione_exp.normalize() * spostamento_exp
                        )

                # Calcolo della distanza aggiornata
                distanza_sfera = posizione_centro_giocatore.distance_to(
                    sfera["posizione"]
                )

                # Controllo della distanza di raccolta
                if distanza_sfera <= raggio_raccolta_exp:

                    # Aggiunta dell'esperienza
                    esperienza_giocatore += sfera["quantita"]

                    # Conteggio permanente delle sfere EXP raccolte
                    sfere_raccolte = incrementa_statistica(
                        "sfere_exp_raccolte"
                    )

                    # Controllo degli achievement
                    if sfere_raccolte >= 100:
                        sblocca_achievement("collezionista")

                    if sfere_raccolte >= 1000:
                        sblocca_achievement("accumulatore")

                    # Rimozione della sfera raccolta
                    sfere_exp.remove(sfera)

                    # Controllo dell'aumento di livello
                    if esperienza_giocatore >= esperienza_necessaria:

                        # Consumo dell'esperienza necessaria
                        esperienza_giocatore -= esperienza_necessaria

                        # Aumento del livello
                        livello_giocatore += 1

                        # Controllo degli achievement di progressione
                        if livello_giocatore >= 5:
                            sblocca_achievement("principiante")

                        if livello_giocatore >= 10:
                            sblocca_achievement("in_crescita")

                        if livello_giocatore >= 20:
                            sblocca_achievement("veterano")

                        if livello_giocatore >= 30:
                            sblocca_achievement("leggenda")

                        if livello_giocatore >= 40:
                            sblocca_achievement("inarrestabile")

                        if livello_giocatore >= 50:
                            sblocca_achievement("oltre_ogni_limite")

                        # Aumento dell'esperienza richiesta
                        esperienza_necessaria += 50

                        # Generazione delle tre carte
                        carte_level_up = genera_carte_level_up()

                        # Apertura della schermata di level-up
                        schermata_level_up = True

                        # Riproduzione del suono del level-up
                        riproduci_effetto("level_up")

                        # Blocco immediato del tempo
                        dt = 0

            # Disattivazione quando tutte le sfere sono state raccolte
            if not sfere_exp:
                calamita_attiva = False

    # Selezione della superficie dedicata al mondo
    schermo = superficie_mondo

    # Aggiornamento immediato della posizione della telecamera
    camera_x = giocatore.centerx
    camera_y = giocatore.centery

    # Raggio massimo della visuale nelle coordinate del mondo
    raggio_visuale = (
        larghezza_mondo // 4
        + altezza_mondo // 2
    )

    # Margine per includere gli elementi che sporgono dalla visuale
    margine_visuale = 192

    # Area del mondo che può essere visibile dalla telecamera
    raggio_visuale += margine_visuale

    schermo_visibile = pygame.Rect(
        camera_x - raggio_visuale,
        camera_y - raggio_visuale,
        raggio_visuale * 2,
        raggio_visuale * 2
    )

    # Pulizia trasparente della superficie del mondo
    schermo.fill((0, 0, 0, 0))
    
    # Lista degli elementi da disegnare
    elementi_disegno = []

    # Orientamento degli elementi che devono essere ribaltati
    orientamenti_disegno = {}

    # Disegno della zona attuale
    if zona_corrente == "hub":

        # Aggiunta dei alberi dell'hub
        for albero in alberi_hub:

            # Punto di appoggio del albero sulla base della hitbox
            punto_appoggio_albero = (
                albero.centerx,
                albero.bottom
            )

            # Rettangolo grafico del albero
            rettangolo_albero = crea_rettangolo_grafico(
                punto_appoggio_albero,
                texture_albero
            )

            # Aggiunta del albero agli elementi da disegnare
            elementi_disegno.append((
                albero.bottom,
                texture_albero,
                rettangolo_albero
            ))

        # Punto di appoggio del portale
        punto_appoggio_portale = (portale_hub.centerx, portale_hub.bottom)

        # Rettangolo grafico del portale
        rettangolo_portale = crea_rettangolo_grafico(
            punto_appoggio_portale,
            texture_portale
        )

        # Aggiunta del portale
        elementi_disegno.append((portale_hub.bottom, texture_portale, rettangolo_portale))

        # Punto di appoggio della cassa
        punto_appoggio_cassa = (cassa_hub.centerx, cassa_hub.bottom)

        # Rettangolo grafico della cassa
        rettangolo_cassa = crea_rettangolo_grafico(
            punto_appoggio_cassa,
            texture_cassa
        )

        # Aggiunta della cassa
        elementi_disegno.append((cassa_hub.bottom, texture_cassa, rettangolo_cassa))

        # Punto di appoggio della bacheca
        punto_appoggio_bacheca = (
            bacheca_hub.centerx,
            bacheca_hub.bottom
        )

        # Rettangolo grafico della bacheca
        rettangolo_bacheca = crea_rettangolo_grafico(
            punto_appoggio_bacheca,
            texture_bacheca
        )

        # Aggiunta della bacheca
        elementi_disegno.append((
            bacheca_hub.bottom,
            texture_bacheca,
            rettangolo_bacheca
        ))

        # Punto di appoggio del computer
        punto_appoggio_pc = (
            pc_hub.centerx,
            pc_hub.bottom
        )

        # Rettangolo grafico del computer
        rettangolo_pc = crea_rettangolo_grafico(
            punto_appoggio_pc,
            texture_pc
        )

        # Aggiunta del computer
        elementi_disegno.append((
            pc_hub.bottom,
            texture_pc,
            rettangolo_pc
        ))

    else:

        # Aggiunta degli alberi del dungeon
        for chunk_x, chunk_y in chunk_attivi:

            # Recupero delle hitbox degli alberi
            alberi_del_chunk = ottieni_alberi_chunk(chunk_x, chunk_y)

            for albero in alberi_del_chunk:

                # Punto di appoggio dell'albero sulla base della hitbox
                punto_appoggio_albero = (
                    albero.centerx,
                    albero.bottom
                )

                # Rettangolo grafico dell'albero
                rettangolo_albero = texture_albero.get_rect(
                    midbottom=punto_appoggio_albero
                )

                # Profondità dell'albero
                profondita_albero = albero.bottom

                # Aggiunta dell'albero solo se visibile
                if rettangolo_albero.colliderect(schermo_visibile):
                    elementi_disegno.append((
                        profondita_albero,
                        texture_albero,
                        rettangolo_albero
                    ))

        # Aggiunta degli oggetti ambientali
        for coordinate in chunk_attivi:

            statue, fontane, librerie = oggetti_chunk[coordinate]

            for statua in statue:

                # Controllo se la statua è stata utilizzata
                if id(statua) in statue_utilizzate:
                    texture_statua_attuale = texture_statua_usata
                else:
                    texture_statua_attuale = texture_statua

                # Punto di appoggio della statua sulla base della hitbox
                punto_appoggio_statua = (statua.centerx, statua.bottom)

                # Rettangolo grafico della statua
                rettangolo_statua = crea_rettangolo_grafico(
                    punto_appoggio_statua,
                    texture_statua_attuale
                )

                # Punto di profondità della statua
                profondita_statua = statua.bottom

                # Aggiunta della statua solo se visibile
                if rettangolo_statua.colliderect(schermo_visibile):
                    elementi_disegno.append((
                        profondita_statua,
                        texture_statua_attuale,
                        rettangolo_statua
                    ))

            for fontana in fontane:

                # Controllo se la fontana è stata utilizzata
                if id(fontana) in fontane_utilizzate:
                    texture_fontana_attuale = texture_fontana_usata
                else:
                    texture_fontana_attuale = texture_fontana

                # Punto di appoggio della fontana sulla base della hitbox
                punto_appoggio_fontana = (fontana.centerx, fontana.bottom)

                # Rettangolo grafico della fontana
                rettangolo_fontana = crea_rettangolo_grafico(
                    punto_appoggio_fontana,
                    texture_fontana_attuale
                )

                # Punto di profondità della fontana
                profondita_fontana = fontana.bottom

                # Aggiunta della fontana solo se visibile
                if rettangolo_fontana.colliderect(schermo_visibile):
                    elementi_disegno.append((profondita_fontana, texture_fontana_attuale, rettangolo_fontana))

            for libreria in librerie:

                # Punto di appoggio della libreria sulla base della hitbox
                punto_appoggio_libreria = (libreria.centerx, libreria.bottom)

                # Rettangolo grafico della libreria
                rettangolo_libreria = crea_rettangolo_grafico(
                    punto_appoggio_libreria,
                    texture_libreria
                )

                # Punto di profondità della libreria
                profondita_libreria = libreria.bottom

                # Aggiunta della libreria solo se visibile
                if rettangolo_libreria.colliderect(schermo_visibile):
                    elementi_disegno.append((profondita_libreria, texture_libreria, rettangolo_libreria))

    # Disegno degli indicatori degli attacchi melee
    if zona_corrente == "dungeon":

        for nemico in nemici:

            # Identificativo del nemico
            identificativo_nemico = id(nemico)

            # Controllo se il nemico sta preparando un attacco
            if identificativo_nemico in attacchi_in_preparazione_nemici:

                # Recupero della direzione dell'attacco
                direzione_attacco = attacchi_in_preparazione_nemici[
                    identificativo_nemico
                ]["direzione"]

                # Disegno del cono di attacco
                disegna_indicatore_attacco(
                    nemico,
                    direzione_attacco,
                    camera_x,
                    camera_y
                )

    # Disegno degli indicatori degli attacchi ranged
    if zona_corrente == "dungeon":

        for nemico in nemici_ranged:

            # Identificativo del nemico
            identificativo_nemico = id(nemico)

            # Controllo se il nemico sta preparando un attacco
            if identificativo_nemico in attacchi_ranged_in_preparazione:

                # Recupero della direzione del proiettile
                direzione_attacco = attacchi_ranged_in_preparazione[
                    identificativo_nemico
                ]["direzione"]

                # Disegno della traiettoria rossa
                disegna_indicatore_attacco_ranged(
                    nemico,
                    direzione_attacco,
                    camera_x,
                    camera_y
                )

    # Texture del giocatore da disegnare
    texture_giocatore_frame = texture_giocatore

    # Animazioni del giocatore con pistola
    if arma_selezionata == 1:

        # Durata del frame di sparo
        durata_frame_pistola = 0.12

        # Attacco: priorità sulla camminata
        if (
            timer_attacco_pistola > 0
            and timer_attacco_pistola >
            intervallo_attacco_pistola - durata_frame_pistola
        ):
            texture_giocatore_frame = texture_attacco_pistola

        # Camminata
        elif giocatore_in_movimento:

            # Durata di ciascun frame in millisecondi
            durata_frame_camminata = 150

            frame_camminata = (
                int(tempo_animazioni * 1000) // durata_frame_camminata
            ) % 2

            if frame_camminata == 0:
                texture_giocatore_frame = texture_giocatore_originale

            else:
                texture_giocatore_frame = texture_giocatore_camminata1

        # Riposo
        else:
            texture_giocatore_frame = texture_giocatore_originale

    # Punto di appoggio del giocatore
    punto_appoggio_giocatore = (giocatore.centerx, giocatore.bottom)

    # Rettangolo grafico del giocatore
    rettangolo_giocatore = crea_rettangolo_grafico(
        punto_appoggio_giocatore,
        texture_giocatore_frame
    )

    # Direzione grafica del giocatore
    orientamento_giocatore = verso_sinistra_giocatore

    # Durante lo sparo, il giocatore guarda il bersaglio
    if (
        arma_selezionata == 1
        and timer_attacco_pistola > intervallo_attacco_pistola - 0.12
    ):
        orientamento_giocatore = verso_sinistra_attacco_pistola

    # Aggiornamento dell'orientamento del giocatore
    orientamenti_disegno[id(rettangolo_giocatore)] = orientamento_giocatore

    # Profondità isometrica del giocatore
    profondita_giocatore = (
        giocatore.centerx + giocatore.bottom
    )

    # Aggiunta del giocatore
    elementi_disegno.append((
        profondita_giocatore,
        texture_giocatore_frame,
        rettangolo_giocatore
    ))

    # Individuazione degli oggetti che coprono realmente il giocatore
    oggetti_da_rendere_trasparenti = set()

    # Texture degli elementi ambientali che possono coprire il giocatore
    texture_ambientali = (
        texture_albero,
        texture_statua,
        texture_statua_usata,
        texture_fontana,
        texture_fontana_usata,
        texture_libreria,
        texture_portale,
        texture_cassa,
        texture_bacheca,
        texture_pc
    )

    # Conversione del punto di appoggio del giocatore in coordinate isometriche
    posizione_x, posizione_y = converti_coordinate_schermo(
        giocatore.centerx,
        giocatore.bottom,
        camera_x,
        camera_y
    )

    # Rettangolo del giocatore nella posizione effettivamente disegnata
    rettangolo_giocatore_schermo = texture_giocatore.get_rect(
        midbottom=(posizione_x, posizione_y)
    )

    # Zona inferiore del giocatore utilizzata per rilevare l'occlusione
    zona_occlusione_giocatore = pygame.Rect(
        rettangolo_giocatore_schermo.centerx - rettangolo_giocatore_schermo.width * 0.4,
        rettangolo_giocatore_schermo.bottom - rettangolo_giocatore_schermo.height * 0.55,
        round(rettangolo_giocatore_schermo.width * 0.8),
        round(rettangolo_giocatore_schermo.height * 0.55)
    )

    # Maschera della zona inferiore del giocatore
    maschera_giocatore = pygame.mask.Mask(
        zona_occlusione_giocatore.size,
        fill=True
    )

    for profondita, texture, rettangolo in elementi_disegno:

        # Consideriamo soltanto gli elementi ambientali
        if texture not in texture_ambientali:
            continue

        # Calcolo della profondità isometrica dell'elemento
        profondita_elemento = rettangolo.centerx + rettangolo.bottom

        # L'elemento deve trovarsi davanti al giocatore
        if profondita_elemento <= profondita_giocatore:
            continue

        # Recupero del punto di appoggio inferiore dell'elemento
        punto_x = rettangolo.centerx
        punto_y = rettangolo.bottom

        # Conversione del punto di appoggio in coordinate isometriche
        posizione_x, posizione_y = converti_coordinate_schermo(
            punto_x,
            punto_y,
            camera_x,
            camera_y
        )

        # Rettangolo dell'oggetto ancorato alla base
        rettangolo_oggetto_schermo = texture.get_rect(
            midbottom=(posizione_x, posizione_y)
        )

        # Controllo preliminare della sovrapposizione
        if not rettangolo_oggetto_schermo.colliderect(
            zona_occlusione_giocatore
        ):
            continue

        # Recupero della maschera dei pixel visibili dell'oggetto
        maschera_oggetto = maschere_texture_ambientali[id(texture)]

        # Posizione della zona del giocatore rispetto alla texture
        offset_maschera = (
            zona_occlusione_giocatore.left - rettangolo_oggetto_schermo.left,
            zona_occlusione_giocatore.top - rettangolo_oggetto_schermo.top
        )

        # Controllo della sovrapposizione dei pixel effettivamente visibili
        if maschera_oggetto.overlap(
            maschera_giocatore,
            offset_maschera
        ) is not None:

            oggetti_da_rendere_trasparenti.add(id(rettangolo))

    # Aggiunta dei nemici normali
    for nemico in nemici:

        # Identificativo del nemico
        identificativo_nemico = id(nemico)

        # Texture predefinita
        texture_nemico_frame = texture_nemico

        # Attacco: priorità sulla camminata
        if identificativo_nemico in attacchi_in_preparazione_nemici:

            texture_nemico_frame = texture_attacco_nemico

        # Movimento
        else:

            # Distanza dal giocatore
            distanza_giocatore = pygame.Vector2(
                giocatore.centerx - nemico.centerx,
                giocatore.centery - nemico.centery
            ).length()

            # Animazione solo quando il nemico si avvicina
            if distanza_giocatore > portata_attacco_nemico:

                # Durata di ciascun frame in millisecondi
                durata_frame_camminata_nemico = 150

                frame_camminata_nemico = (
                    int(tempo_animazioni * 1000)
                    // durata_frame_camminata_nemico
                ) % 2

                if frame_camminata_nemico == 1:
                    texture_nemico_frame = texture_nemico_camminata1

        # Punto di appoggio del nemico
        punto_appoggio_nemico = (nemico.centerx, nemico.bottom)

        # Rettangolo grafico del nemico
        rettangolo_nemico = crea_rettangolo_grafico(
            punto_appoggio_nemico,
            texture_nemico_frame
        )

        if rettangolo_nemico.colliderect(schermo_visibile):

            elementi_disegno.append((
                nemico.bottom,
                texture_nemico_frame,
                rettangolo_nemico
            ))

            # Orientamento verso il giocatore
            orientamenti_disegno[id(rettangolo_nemico)] = aggiorna_orientamento_nemico(nemico)

    # Aggiunta dei nemici ranged
    for nemico in nemici_ranged:

        # Identificativo del nemico
        identificativo_nemico = id(nemico)

        # Texture predefinita
        texture_ranged_frame = texture_nemico_ranged

        # Attacco: priorità sulla camminata
        if identificativo_nemico in attacchi_ranged_in_preparazione:

            texture_ranged_frame = texture_attacco_nemico_ranged

        # Movimento
        else:

            # Distanza dal giocatore
            distanza_giocatore = pygame.Vector2(
                giocatore.centerx - nemico.centerx,
                giocatore.centery - nemico.centery
            ).length()

            # Animazione solo quando il nemico si avvicina
            if distanza_giocatore > 250:

                # Durata di ciascun frame in millisecondi
                durata_frame_camminata_ranged = 150

                frame_camminata_ranged = (
                    int(tempo_animazioni * 1000)
                    // durata_frame_camminata_ranged
                ) % 2

                if frame_camminata_ranged == 1:
                    texture_ranged_frame = texture_nemico_ranged_camminata1

        # Punto di appoggio del nemico
        punto_appoggio_ranged = (nemico.centerx, nemico.bottom)

        # Rettangolo grafico del nemico
        rettangolo_ranged = crea_rettangolo_grafico(
            punto_appoggio_ranged,
            texture_ranged_frame
        )

        if rettangolo_ranged.colliderect(schermo_visibile):

            elementi_disegno.append((
                nemico.bottom,
                texture_ranged_frame,
                rettangolo_ranged
            ))

            # Orientamento verso il giocatore
            orientamenti_disegno[id(rettangolo_ranged)] = aggiorna_orientamento_nemico(nemico)

    # Aggiunta dei miniboss e del boss
    for nemico in miniboss1:

        rect_grafico = crea_rettangolo_grafico(
            (nemico.centerx, nemico.bottom),
            texture_miniboss1
        )

        if rect_grafico.colliderect(schermo_visibile):

            elementi_disegno.append((
                nemico.bottom,
                texture_miniboss1,
                rect_grafico
            ))

            # Orientamento verso il giocatore
            orientamenti_disegno[id(rect_grafico)] = aggiorna_orientamento_nemico(nemico)

    for nemico in miniboss2:

        rect_grafico = crea_rettangolo_grafico(
            (nemico.centerx, nemico.bottom),
            texture_miniboss2
        )

        if rect_grafico.colliderect(schermo_visibile):

            elementi_disegno.append((
                nemico.bottom,
                texture_miniboss2,
                rect_grafico
            ))

            # Orientamento verso il giocatore
            orientamenti_disegno[id(rect_grafico)] = aggiorna_orientamento_nemico(nemico)

    for nemico in boss:

        rect_grafico = crea_rettangolo_grafico(
            (nemico.centerx, nemico.bottom),
            texture_boss
        )

        if rect_grafico.colliderect(schermo_visibile):

            elementi_disegno.append((
                nemico.bottom,
                texture_boss,
                rect_grafico
            ))

            # Orientamento verso il giocatore
            orientamenti_disegno[id(rect_grafico)] = aggiorna_orientamento_nemico(nemico)

    # Identificativi di tutti i nemici ancora presenti
    identificativi_nemici_attivi = (
        {id(nemico) for nemico in nemici}
        | {id(nemico) for nemico in nemici_ranged}
        | {id(nemico) for nemico in miniboss1}
        | {id(nemico) for nemico in miniboss2}
        | {id(nemico) for nemico in boss}
    )

    # Rimozione degli orientamenti dei nemici eliminati
    for identificativo in list(orientamenti_nemici):

        if identificativo not in identificativi_nemici_attivi:
            orientamenti_nemici.pop(identificativo)

    # Aggiunta delle sfere di esperienza agli elementi da disegnare
    if zona_corrente == "dungeon":

        for sfera in sfere_exp:

            # Recupero della texture della sfera
            texture_sfera = sfera["texture"]

            # Creazione del rettangolo grafico centrato sulla posizione
            rettangolo_sfera = texture_sfera.get_rect(
                center=(
                    round(sfera["posizione"].x),
                    round(sfera["posizione"].y)
                )
            )

            # Disegno soltanto delle sfere visibili
            if rettangolo_sfera.colliderect(schermo_visibile):

                # Aggiunta alla lista degli elementi da disegnare
                elementi_disegno.append((
                    rettangolo_sfera.centerx + rettangolo_sfera.bottom,
                    texture_sfera,
                    rettangolo_sfera
                ))

    # Aggiunta delle calamite agli elementi da disegnare
    if zona_corrente == "dungeon":

        for calamita in calamite:

            # Creazione del rettangolo grafico centrato sulla posizione
            rettangolo_calamita = texture_calamita.get_rect(
                center=(
                    round(calamita["posizione"].x),
                    round(calamita["posizione"].y)
                )
            )

            # Disegno soltanto delle calamite visibili
            if rettangolo_calamita.colliderect(schermo_visibile):

                # Aggiunta alla lista degli elementi da disegnare
                elementi_disegno.append((
                    rettangolo_calamita.centerx + rettangolo_calamita.bottom,
                    texture_calamita,
                    rettangolo_calamita
                ))

    # Aggiunta delle pozioni agli elementi da disegnare
    if zona_corrente == "dungeon":

        for pozione in pozioni:

            # Creazione del rettangolo grafico centrato sulla posizione
            rettangolo_pozione = texture_pozione.get_rect(
                center=(
                    round(pozione["posizione"].x),
                    round(pozione["posizione"].y)
                )
            )

            # Disegno soltanto delle pozioni visibili
            if rettangolo_pozione.colliderect(schermo_visibile):

                # Aggiunta alla lista degli elementi da disegnare
                elementi_disegno.append((
                    rettangolo_pozione.centerx + rettangolo_pozione.bottom,
                    texture_pozione,
                    rettangolo_pozione
                ))

    # Aggiunta dei proiettili agli elementi da disegnare
    if zona_corrente == "dungeon":

        # Proiettili del giocatore
        for proiettile in proiettili_giocatore:

            # Recupero della texture specifica del proiettile
            texture_proiettile_corrente = proiettile["texture"]

            # Creazione del rettangolo grafico centrato sulla posizione
            rettangolo_proiettile = texture_proiettile_corrente.get_rect(
                center=(
                    round(proiettile["posizione"].x),
                    round(proiettile["posizione"].y)
                )
            )

            # Aggiunta agli elementi da disegnare
            elementi_disegno.append((
                rettangolo_proiettile.centerx + rettangolo_proiettile.bottom,
                texture_proiettile_corrente,
                rettangolo_proiettile
            ))

        # Proiettili dei nemici ranged
        for proiettile in proiettili_ranged:

            # Creazione del rettangolo grafico centrato sulla posizione
            rettangolo_proiettile = texture_proiettile.get_rect(
                center=(
                    round(proiettile["posizione"].x),
                    round(proiettile["posizione"].y)
                )
            )

            # Aggiunta agli elementi da disegnare
            elementi_disegno.append((
                rettangolo_proiettile.centerx + rettangolo_proiettile.bottom,
                texture_proiettile,
                rettangolo_proiettile
            ))


    # Texture la cui posizione viene identificata dal centro
    texture_con_centro = (
        texture_exp,
        texture_exp_media,
        texture_exp_grande,
        texture_calamita,
        texture_pozione,
        texture_proiettile_pistola,
        texture_proiettile_scettro,
        texture_proiettile_balestra,
        texture_proiettile
        )

    # Ordinamento degli elementi in base alla profondità isometrica
    elementi_disegno.sort(
        key=lambda elemento: (
            elemento[2].centerx
            + (
                elemento[2].centery
                if elemento[1] in texture_con_centro
                else elemento[2].bottom
            )
        )
    )

    # Effetto lampeggiante durante l'invulnerabilità
    if tempo_invulnerabilita > 0:

        if (int(tempo_animazioni * 1000) // 100) % 2 == 0:
            texture_giocatore_frame.set_alpha(0)
        else:
            texture_giocatore_frame.set_alpha(255)

    else:
        texture_giocatore_frame.set_alpha(255)

    # Disegno dell'animazione del coltello
    if (zona_corrente == "dungeon"
        and not gioco_terminato
        and not schermata_selezione_arma
        and arma_selezionata == 1
        and tempo_animazione_coltello > 0):

        disegna_area_coltello(
            direzione_attacco_coltello,
            tempo_animazione_coltello,
            camera_x,
            camera_y,
            portata_animazione_coltello,
            ampiezza_animazione_coltello
        )

    # Disegno dell'animazione della katana
    if (zona_corrente == "dungeon"
        and not gioco_terminato
        and not schermata_selezione_arma
        and arma_selezionata == 2
        and tempo_animazione_katana > 0):

        disegna_area_katana(
            direzione_attacco_katana,
            tempo_animazione_katana,
            camera_x,
            camera_y,
            portata_animazione_katana,
            ampiezza_animazione_katana
        )


    # Disegno dell'animazione della kusarigama
    if (zona_corrente == "dungeon"
        and not gioco_terminato
        and not schermata_selezione_arma
        and arma_selezionata == 4
        and tempo_animazione_kusarigama > 0):

        disegna_area_kusarigama(
            direzione_attacco_kusarigama,
            tempo_animazione_kusarigama,
            camera_x,
            camera_y,
            portata_animazione_kusarigama,
            ampiezza_animazione_kusarigama
        )

    # Disegno degli elementi ordinati per profondità
    for profondita, texture, rettangolo in elementi_disegno:

        # Individuazione dell'ombra
        if texture is texture_giocatore_frame:

            ombra = ombra_giocatore

        elif (
            texture is texture_nemico
            or texture is texture_nemico_camminata1
            or texture is texture_attacco_nemico
        ):

            ombra = ombra_nemico

        elif (
            texture is texture_nemico_ranged
            or texture is texture_nemico_ranged_camminata1
            or texture is texture_attacco_nemico_ranged
        ):

            ombra = ombra_nemico_ranged

        else:

            ombra = None

        # Disegno dell'ombra
        if ombra is not None:

            # Conversione del punto di appoggio del personaggio
            posizione_ombra_x, posizione_ombra_y = converti_coordinate_schermo(
                rettangolo.centerx,
                rettangolo.bottom,
                camera_x,
                camera_y
            )

            # Centratura dell'ombra sotto i piedi
            posizione_ombra_x -= ombra.get_width() // 2
            posizione_ombra_y -= ombra.get_height() // 2

            # Disegno dell'ombra
            schermo.blit(
                ombra,
                (
                    posizione_ombra_x,
                    posizione_ombra_y
                )
            )

        if texture in texture_con_centro:

            # Conversione del centro in coordinate isometriche
            posizione_x, posizione_y = converti_coordinate_schermo(
                rettangolo.centerx,
                rettangolo.centery,
                camera_x,
                camera_y
            )

            # Creazione del rettangolo centrato
            rettangolo_schermo = texture.get_rect(
                center=(
                    posizione_x,
                    posizione_y
                )
            )

        else:

            # Conversione del punto di appoggio in coordinate isometriche
            posizione_x, posizione_y = converti_coordinate_schermo(
                rettangolo.centerx,
                rettangolo.bottom,
                camera_x,
                camera_y
            )

            # Creazione del rettangolo ancorato in basso
            rettangolo_schermo = texture.get_rect(
                midbottom=(
                    posizione_x,
                    posizione_y
                )
            )

        # Recupero della texture da disegnare
        texture_disegno = texture

        # Trasparenza degli oggetti che coprono il giocatore
        if id(rettangolo) in oggetti_da_rendere_trasparenti:
            texture_disegno = texture.copy()
            texture_disegno.set_alpha(90)

        # Controllo dell'orientamento
        if orientamenti_disegno.get(id(rettangolo), False):

            # Ribaltamento orizzontale della texture
            texture_disegno = pygame.transform.flip(
                texture_disegno,
                True,
                False
            )

    # Disegno delle barre della salute dei nemici normali danneggiati
    for nemico in nemici:

        identificativo = id(nemico)

        if salute_nemici[identificativo] < salute_massima_nemico:

            disegna_barra_salute_nemico_normale(
                nemico,
                salute_nemici[identificativo],
                salute_massima_nemico,
                camera_x,
                camera_y
            )

    # Disegno delle barre della salute dei nemici ranged danneggiati
    for nemico in nemici_ranged:

        identificativo = id(nemico)

        if salute_nemici[identificativo] < salute_massima_nemico_ranged:

            disegna_barra_salute_nemico_normale(
                nemico,
                salute_nemici[identificativo],
                salute_massima_nemico_ranged,
                camera_x,
                camera_y
            )

    # Disegno delle barre della salute dei miniboss e del boss
    for nemici_speciali, salute_massima_speciale, altezza_texture in (
        (miniboss1, salute_massima_miniboss1, 75),
        (miniboss2, salute_massima_miniboss2, 75),
        (boss, salute_massima_boss, 110)
    ):

        for nemico in nemici_speciali:

            identificativo = id(nemico)

            # Disegno solo se il nemico è stato danneggiato
            if (
                identificativo in salute_nemici_speciali
                and salute_nemici_speciali[identificativo] < salute_massima_speciale
            ):

                disegna_barra_salute_nemico(
                    nemico,
                    salute_nemici_speciali[identificativo],
                    salute_massima_speciale,
                    camera_x,
                    camera_y,
                    altezza_texture
                )

    # Pulizia della finestra principale
    schermo_finestra.fill((150, 150, 150))

    # Pavimento dell'hub
    if zona_corrente == "hub":

        for riga in range(righe_hub):
            for colonna in range(colonne_hub):

                # Coordinate originali della cella
                x_mondo = colonna * tile_size
                y_mondo = riga * tile_size

                # Conversione delle coordinate in prospettiva isometrica
                x, y = converti_coordinate_schermo(
                    x_mondo,
                    y_mondo,
                    camera_x,
                    camera_y
                )

                # Ridimensionamento in base alla risoluzione
                x = round(x * scala_mondo)
                y = round(y * scala_mondo)

                # Dimensioni della cella isometrica
                larghezza = round(larghezza_tile_iso * scala_mondo)
                altezza = round(altezza_tile_iso * scala_mondo)

                # Recupero della texture isometrica
                texture_tile = ottieni_texture_pavimento_iso(
                    larghezza,
                    altezza
                )

                # Posizionamento della texture
                rettangolo_tile = texture_tile.get_rect(
                    center=(x, y + altezza // 2)
                )

                # Disegno della texture
                schermo_finestra.blit(
                    texture_tile,
                    rettangolo_tile
                )

    # Pavimento del dungeon
    elif zona_corrente == "dungeon":

        for chunk_x, chunk_y in chunk_attivi:

            for riga in range(dimensione_chunk):
                for colonna in range(dimensione_chunk):

                    # Coordinate originali della cella
                    x_mondo = (
                        chunk_x * dimensione_chunk_pixel
                        + colonna * tile_size
                    )

                    y_mondo = (
                        chunk_y * dimensione_chunk_pixel
                        + riga * tile_size
                    )

                    # Controllo approssimativo della visibilità
                    pavimento = pygame.Rect(
                        x_mondo,
                        y_mondo,
                        tile_size,
                        tile_size
                    )

                    if pavimento.colliderect(schermo_visibile):

                        # Conversione delle coordinate in prospettiva isometrica
                        x, y = converti_coordinate_schermo(
                            x_mondo,
                            y_mondo,
                            camera_x,
                            camera_y
                        )

                        # Ridimensionamento in base alla risoluzione
                        x = round(x * scala_mondo)
                        y = round(y * scala_mondo)

                        # Dimensioni della cella isometrica
                        larghezza = round(larghezza_tile_iso * scala_mondo)
                        altezza = round(altezza_tile_iso * scala_mondo)

                        # Recupero della texture isometrica
                        texture_tile = ottieni_texture_pavimento_iso(
                            larghezza,
                            altezza
                        )

                        # Posizionamento della texture
                        rettangolo_tile = texture_tile.get_rect(
                            center=(x, y + altezza // 2)
                        )

                        # Disegno della texture
                        schermo_finestra.blit(
                            texture_tile,
                            rettangolo_tile
                        )

    # Ridimensionamento del mondo alla risoluzione effettiva
    mondo_scalato = pygame.transform.smoothscale(
        superficie_mondo,
        (larg, alt)
    )

    # Disegno del mondo sopra il pavimento
    schermo_finestra.blit(
        mondo_scalato,
        (0, 0)
    )

    # Disegno delle texture originali ad alta risoluzione
    for profondita, texture, rettangolo in elementi_disegno:

        # Recupero del nome della texture originale
        nome_texture = texture_originali_render.get(id(texture))

        # Salto delle texture senza originale dedicata
        if nome_texture is None:
            continue

        # Recupero della texture originale ridimensionata
        texture_alta = ottieni_texture_mondo(
            nome_texture,
            texture.get_size()
        )

        # Conservazione della trasparenza del giocatore
        if texture is texture_giocatore_frame:
            texture_alta = texture_alta.copy()
            texture_alta.set_alpha(texture.get_alpha())

        # Trasparenza degli oggetti che coprono il giocatore
        if id(rettangolo) in oggetti_da_rendere_trasparenti:
            texture_alta = texture_alta.copy()
            texture_alta.set_alpha(90)

        # Controllo del tipo di ancoraggio della texture
        if texture in texture_con_centro:

            # Recupero del centro dell'elemento
            punto_appoggio_x = rettangolo.centerx
            punto_appoggio_y = rettangolo.centery

        else:

            # Recupero del punto di appoggio inferiore
            punto_appoggio_x = rettangolo.centerx
            punto_appoggio_y = rettangolo.bottom

        # Conversione del punto di appoggio in coordinate isometriche
        x, y = converti_coordinate_schermo(
            punto_appoggio_x,
            punto_appoggio_y,
            camera_x,
            camera_y
        )

        # Conversione alla risoluzione effettiva
        x = round(x * scala_mondo)
        y = round(y * scala_mondo)

        # Posizionamento della texture rispetto al punto di ancoraggio
        if texture in texture_con_centro:

            x -= texture_alta.get_width() // 2
            y -= texture_alta.get_height() // 2

        else:

            x -= texture_alta.get_width() // 2
            y -= texture_alta.get_height()

        # Controllo dell'orientamento
        if orientamenti_disegno.get(id(rettangolo), False):

            # Ribaltamento della texture originale
            texture_alta = pygame.transform.flip(
                texture_alta,
                True,
                False
            )

        # Disegno della texture originale
        schermo_finestra.blit(
            texture_alta,
            (x, y)
        )

    # Disegno dei suggerimenti sopra tutti gli elementi del mondo
    schermo = schermo_finestra

    # Disegno dei numeri dei danni
    if mostra_numeri_danno and zona_corrente == "dungeon":

        # Creazione del carattere
        font_danno = pygame.font.SysFont(
            "arial",
            round(22 * scala_mondo),
            bold=True
        )

        for numero in numeri_danno:

            # Conversione delle coordinate in prospettiva isometrica
            posizione_schermo = converti_coordinate_schermo(
                numero["posizione"].x,
                numero["posizione"].y,
                camera_x,
                camera_y
            )

            # Ridimensionamento alla risoluzione effettiva
            posizione_schermo = (
                round(posizione_schermo[0] * scala_mondo),
                round(posizione_schermo[1] * scala_mondo)
            )

            # Scelta del colore in base al tipo di colpo
            if numero["critico"]:
                colore_danno = (255, 50, 50)

            else:
                colore_danno = (255, 255, 255)

            # Creazione del testo
            testo_danno = font_danno.render(
                str(numero["valore"]),
                True,
                colore_danno
            )

            # Dissolvenza progressiva
            opacita = round(
                255 * numero["timer"] / 0.8
            )
            testo_danno.set_alpha(opacita)

            # Disegno centrato sulla posizione
            rettangolo_danno = testo_danno.get_rect(
                center=posizione_schermo
            )

            schermo.blit(
                testo_danno,
                rettangolo_danno
            )

    # Suggerimento per interagire con gli oggetti dell'hub
    if zona_corrente == "hub":

        # Controllo della vicinanza al portale
        area_interazione_portale = portale_hub.copy()

        if giocatore.colliderect(area_interazione_portale):

            # Calcolo della posizione sopra il portale
            posizione_suggerimento_portale = calcola_posizione_suggerimento(
                portale_hub,
                texture_portale,
                camera_x,
                camera_y
            )

            # Disegno del suggerimento
            disegna_suggerimento_interazione(
                "Premi E per interagire",
                posizione_suggerimento_portale
            )

        # Controllo della vicinanza alla cassa
        area_interazione_cassa = cassa_hub.inflate(40, 40)

        # Controllo della vicinanza alla bacheca
        area_interazione_bacheca = bacheca_hub.inflate(40, 40)

        if giocatore.colliderect(area_interazione_cassa):

            # Calcolo della posizione sopra la cassa
            posizione_suggerimento_cassa = calcola_posizione_suggerimento(
                cassa_hub,
                texture_cassa,
                camera_x,
                camera_y
            )

            # Disegno del suggerimento
            disegna_suggerimento_interazione(
                "Premi E per interagire",
                posizione_suggerimento_cassa
            )

        elif giocatore.colliderect(area_interazione_bacheca):

            # Calcolo della posizione sopra la bacheca
            posizione_suggerimento_bacheca = calcola_posizione_suggerimento(
                bacheca_hub,
                texture_bacheca,
                camera_x,
                camera_y
            )

            # Disegno del suggerimento
            disegna_suggerimento_interazione(
                "Premi E per consultare",
                posizione_suggerimento_bacheca
            )

        elif giocatore.colliderect(pc_hub.inflate(40, 40)):

            # Calcolo della posizione sopra il computer
            posizione_suggerimento_pc = calcola_posizione_suggerimento(
                pc_hub,
                texture_pc,
                camera_x,
                camera_y
            )

            # Disegno del suggerimento
            disegna_suggerimento_interazione(
                "Premi E per consultare",
                posizione_suggerimento_pc
            )

    # Suggerimento per interagire con gli oggetti del dungeon
    elif zona_corrente == "dungeon":

        # Controllo delle statue
        for statua in statue_chunk:

            # Le statue utilizzate non mostrano suggerimenti
            if id(statua) in statue_utilizzate:
                continue

            # Area in cui è possibile interagire
            area_interazione_statua = statua.inflate(40, 40)

            if giocatore.colliderect(area_interazione_statua):

                # Calcolo della posizione sopra la statua
                posizione_suggerimento_statua = calcola_posizione_suggerimento(
                    statua,
                    texture_statua,
                    camera_x,
                    camera_y
                )

                # Testo del suggerimento in base alla salute
                if salute_giocatore >= salute_massima:
                    testo_suggerimento_statua = "Salute già al massimo"
                else:
                    testo_suggerimento_statua = "Premi E per curarti"

                # Disegno del suggerimento
                disegna_suggerimento_interazione(
                    testo_suggerimento_statua,
                    posizione_suggerimento_statua
                )

                break

        # Controllo delle fontane
        for fontana in fontane_chunk:

            if id(fontana) in fontane_utilizzate:
                continue

            area_interazione_fontana = fontana.inflate(40, 40)

            if giocatore.colliderect(area_interazione_fontana):

                # Calcolo della posizione sopra la fontana
                posizione_suggerimento_fontana = calcola_posizione_suggerimento(
                    fontana,
                    texture_fontana,
                    camera_x,
                    camera_y
                )

                # Disegno del suggerimento
                disegna_suggerimento_interazione(
                    "Premi E per utilizzare",
                    posizione_suggerimento_fontana
                )

    # Preparazione della superficie dell'interfaccia
    superficie_interfaccia.fill((0, 0, 0, 0))

    # Salvataggio della finestra principale
    schermo_principale = schermo_finestra

    # Da questo punto i disegni dell'interfaccia
    # vengono effettuati sulla superficie dedicata
    schermo = superficie_interfaccia

    # Disegno della barra della salute

    # Posizione e dimensioni della barra HP
    x_hud = round(20 * scala_x)
    y_salute = round(20 * scala_y)

    larghezza_salute_massima = round(larghezza_barra_salute * scala_x)
    altezza_salute = round(altezza_barra_salute * scala_y)

    # Sfondo della barra HP
    pygame.draw.rect(
        schermo,
        colore_sfondo_salute,
        (x_hud, y_salute, larghezza_salute_massima, altezza_salute)
    )

    # Calcolo della percentuale di salute
    percentuale_salute = salute_giocatore / salute_massima
    percentuale_salute = max(0, min(percentuale_salute, 1))

    # Parte rossa della barra HP
    larghezza_salute = round(larghezza_salute_massima * percentuale_salute)

    pygame.draw.rect(
        schermo,
        colore_salute,
        (x_hud, y_salute, larghezza_salute, altezza_salute)
    )

    # Bordo della barra HP
    pygame.draw.rect(
        schermo,
        (20, 20, 20),
        (x_hud, y_salute, larghezza_salute_massima, altezza_salute),
        2
    )

    # Testo della salute
    testo_salute = pygame.font.SysFont(
        None,
        round(24 * scala_y)
    ).render(
        f"{round(salute_giocatore)}/{round(salute_massima)}",
        True,
        (255, 255, 255)
    )

    schermo.blit(
        testo_salute,
        testo_salute.get_rect(
            center=(
                x_hud + larghezza_salute_massima // 2,
                y_salute + altezza_salute // 2
            )
        )
    )

    # Calcolo della percentuale di stamina disponibile
    percentuale_stamina = 1 - (tempo_cooldown_dash / cooldown_dash)
    percentuale_stamina = max(0, min(percentuale_stamina, 1))

    # Posizione e dimensioni della barra stamina
    y_stamina = round(52 * scala_y)
    larghezza_stamina_massima = round(larghezza_barra_stamina * scala_x)
    altezza_stamina = round(altezza_barra_stamina * scala_y)

    # Sfondo della stamina
    pygame.draw.rect(
        schermo,
        colore_sfondo_stamina,
        (x_hud, y_stamina, larghezza_stamina_massima, altezza_stamina)
    )

    # Parte gialla della stamina
    larghezza_stamina = round(larghezza_stamina_massima * percentuale_stamina)

    pygame.draw.rect(
        schermo,
        colore_stamina,
        (x_hud, y_stamina, larghezza_stamina, altezza_stamina)
    )

    # Bordo della stamina
    pygame.draw.rect(
        schermo,
        (20, 20, 20),
        (x_hud, y_stamina, larghezza_stamina_massima, altezza_stamina),
        2
    )

    # Barra dell'esperienza
    if zona_corrente == "dungeon":

        # Dimensioni e posizione della barra
        margine_exp = round(40 * scala_x)
        x_exp = margine_exp
        y_exp = alt - round(42 * scala_y)

        larghezza_exp_massima = larg - margine_exp * 2
        altezza_exp = round(16 * scala_y)

        # Calcolo della percentuale di esperienza
        percentuale_exp = esperienza_giocatore / esperienza_necessaria

        # Sfondo della barra
        pygame.draw.rect(
            schermo,
            (25, 30, 45),
            (
                x_exp,
                y_exp,
                larghezza_exp_massima,
                altezza_exp
            )
        )

        # Parte riempita della barra
        larghezza_exp = round(
            larghezza_exp_massima * percentuale_exp
        )

        pygame.draw.rect(
            schermo,
            (60, 140, 255),
            (
                x_exp,
                y_exp,
                larghezza_exp,
                altezza_exp
            )
        )

        # Bordo della barra
        pygame.draw.rect(
            schermo,
            (15, 20, 35),
            (
                x_exp,
                y_exp,
                larghezza_exp_massima,
                altezza_exp
            ),
            2
        )

        # Livello al centro della barra
        testo_livello = pygame.font.SysFont(
            None,
            round(22 * scala_y)
        ).render(
            f"LV. {livello_giocatore}",
            True,
            (255, 255, 255)
        )

        # Disegno del livello al centro
        schermo.blit(
            testo_livello,
            testo_livello.get_rect(
                center=(
                    larg // 2,
                    y_exp + altezza_exp // 2
                )
            )
        )

    # Visualizzazione del timer solo nel dungeon
    if zona_corrente == "dungeon":

        # Conversione del tempo della run in minuti e secondi
        minuti = int(tempo_run) // 60
        secondi = int(tempo_run) % 60

        # Creazione del testo del timer
        testo_timer = pygame.font.SysFont(
            None,
            round(32 * scala_y)
        ).render(
            f"{minuti:02d}:{secondi:02d}",
            True,
            (255, 255, 255)
        )

        # Disegno del timer
        rettangolo_timer = testo_timer.get_rect(
            center=(larg // 2, round(30 * scala_y))
        )

        schermo.blit(testo_timer, rettangolo_timer)

    # Notifica dello sblocco di un achievement
    if zona_corrente == "dungeon" and notifica_achievement_corrente is not None:

        # Fattore di ridimensionamento
        scala_ui = min(scala_x, scala_y)

        # Dimensioni del pannello
        larghezza_notifica = round(360 * scala_ui)
        altezza_notifica = round(64 * scala_ui)

        # Posizione sotto il timer
        posizione_notifica_y = 55

        # Spostamento verso il basso se è presente il boss
        if boss:
            posizione_notifica_y = 108

        # Rettangolo del pannello
        rettangolo_notifica = pygame.Rect(
            (larg - larghezza_notifica) // 2,
            round(posizione_notifica_y * scala_y),
            larghezza_notifica,
            altezza_notifica
        )

        # Sfondo
        pygame.draw.rect(
            schermo,
            (30, 30, 42),
            rettangolo_notifica,
            border_radius=8
        )

        # Bordo dorato
        pygame.draw.rect(
            schermo,
            (210, 175, 80),
            rettangolo_notifica,
            max(1, round(2 * scala_ui)),
            border_radius=8
        )

        # Recupero dell'icona
        icona_notifica = icone_achievement[
            notifica_achievement_corrente["id"]
        ]

        # Ridimensionamento dell'icona
        icona_notifica = pygame.transform.smoothscale(
            icona_notifica,
            (
                round(48 * scala_ui),
                round(48 * scala_ui)
            )
        )

        # Disegno dell'icona
        schermo.blit(
            icona_notifica,
            (
                rettangolo_notifica.x + round(8 * scala_ui),
                rettangolo_notifica.y + round(8 * scala_ui)
            )
        )

        # Titolo della notifica
        font_notifica = pygame.font.SysFont(
            "arial",
            round(15 * scala_ui),
            bold=True
        )

        testo_notifica = font_notifica.render(
            "ACHIEVEMENT SBLOCCATO",
            True,
            (220, 185, 95)
        )

        schermo.blit(
            testo_notifica,
            (
                rettangolo_notifica.x + round(66 * scala_ui),
                rettangolo_notifica.y + round(10 * scala_ui)
            )
        )

        # Nome dell'achievement
        font_nome_notifica = pygame.font.SysFont(
            "arial",
            round(19 * scala_ui),
            bold=True
        )

        testo_nome_notifica = font_nome_notifica.render(
            notifica_achievement_corrente["nome"],
            True,
            (255, 255, 255)
        )

        schermo.blit(
            testo_nome_notifica,
            (
                rettangolo_notifica.x + round(66 * scala_ui),
                rettangolo_notifica.y + round(32 * scala_ui)
            )
        )

    # Barra della salute del boss
    if zona_corrente == "dungeon" and boss:

        # Fattore di ridimensionamento
        scala_ui = min(scala_x, scala_y)

        # Recupero della salute del boss
        salute_boss = salute_nemici_speciali[id(boss[0])]

        # Calcolo della percentuale di salute
        percentuale_boss = salute_boss / salute_massima_boss
        percentuale_boss = max(0, min(percentuale_boss, 1))

        # Dimensioni della barra
        larghezza_boss = round(600 * scala_ui)
        altezza_boss = round(16 * scala_ui)

        # Posizione centrale della barra
        x_boss = (larg - larghezza_boss) // 2
        y_boss = round(82 * scala_y)

        # Nome del boss
        font_nome_boss = pygame.font.SysFont(
            "arial",
            round(22 * scala_ui),
            bold=True
        )

        testo_nome_boss = font_nome_boss.render(
            "BOSS",
            True,
            (255, 255, 255)
        )

        schermo.blit(
            testo_nome_boss,
            testo_nome_boss.get_rect(
                center=(larg // 2, round(65 * scala_y))
            )
        )

        # Sfondo della barra
        pygame.draw.rect(
            schermo,
            (45, 10, 10),
            (x_boss, y_boss, larghezza_boss, altezza_boss)
        )

        # Parte rossa della barra
        pygame.draw.rect(
            schermo,
            (190, 25, 25),
            (
                x_boss,
                y_boss,
                round(larghezza_boss * percentuale_boss),
                altezza_boss
            )
        )

        # Bordo dorato
        pygame.draw.rect(
            schermo,
            (210, 175, 80),
            (x_boss, y_boss, larghezza_boss, altezza_boss),
            max(1, round(2 * scala_ui))
        )

    # Schermata di selezione dell'arma
    if schermata_selezione_arma:

        # Fattore di ridimensionamento uniforme per icone e testi
        scala_ui = min(scala_x, scala_y)

        # Pannello principale
        pannello_armi = pygame.Rect(
            round(150 * scala_x),
            round(100 * scala_y),
            round(660 * scala_x),
            round(450 * scala_y)
        )

        pygame.draw.rect(schermo, (30, 30, 40), pannello_armi)
        pygame.draw.rect(schermo, (180, 160, 110), pannello_armi, round(3 * scala_ui))

        # Titolo
        font_titolo_armi = pygame.font.SysFont(
            "arial",
            round(32 * scala_ui)
        )

        testo_titolo = font_titolo_armi.render(
            "SCEGLI LA TUA ARMA",
            True,
            (255, 255, 255)
        )

        schermo.blit(
            testo_titolo,
            testo_titolo.get_rect(
                center=(
                    round(480 * scala_x),
                    round(145 * scala_y)
                )
            )
        )

        # Rettangoli ridimensionati dei cinque pulsanti
        rettangoli_armi_originali = [
            rettangolo_arma1,
            rettangolo_arma2,
            rettangolo_arma3,
            rettangolo_arma4,
            rettangolo_arma5
        ]

        rettangoli_armi_disegno = []

        for rettangolo in rettangoli_armi_originali:

            rettangolo_scalato = pygame.Rect(
                round(rettangolo.x * scala_x),
                round(rettangolo.y * scala_y),
                round(rettangolo.width * scala_ui),
                round(rettangolo.height * scala_ui)
            )

            rettangoli_armi_disegno.append(rettangolo_scalato)


        # Disegno dei cinque pulsanti
        posizione_mouse = pygame.mouse.get_pos()

        for numero_arma, rettangolo in enumerate(
            rettangoli_armi_disegno,
            start=1
        ):

            # Controllo del passaggio del mouse
            mouse_sopra = rettangolo.collidepoint(posizione_mouse)

            # Sfondo del pulsante
            if mouse_sopra:
                colore_sfondo_pulsante = (95, 95, 115)
            else:
                colore_sfondo_pulsante = (65, 65, 80)

            pygame.draw.rect(
                schermo,
                colore_sfondo_pulsante,
                rettangolo
            )

            # Bordo dell'arma equipaggiata
            if numero_arma == arma_selezionata:
                colore_bordo = (255, 215, 0)
                spessore_bordo = round(5 * scala_ui)

            # Bordo evidenziato al passaggio del mouse
            elif mouse_sopra:
                colore_bordo = (255, 215, 120)
                spessore_bordo = round(4 * scala_ui)

            else:
                colore_bordo = (180, 160, 110)
                spessore_bordo = round(3 * scala_ui)

            pygame.draw.rect(
                schermo,
                colore_bordo,
                rettangolo,
                spessore_bordo
            )


        # Ridimensionamento delle texture delle cinque armi
        dimensione_icone = round(96 * scala_ui)

        texture_armi = [
            texture_arma1_select,
            texture_arma2_select,
            texture_arma3_select,
            texture_arma4_select,
            texture_arma5_select
        ]

        for texture, rettangolo in zip(
            texture_armi,
            rettangoli_armi_disegno
        ):

            texture_scalata = pygame.transform.scale(
                texture,
                (dimensione_icone, dimensione_icone)
            )

            schermo.blit(
                texture_scalata,
                texture_scalata.get_rect(center=rettangolo.center)
            )

        # Nomi delle cinque armi
        nomi_armi = [
            "Pistola e Coltello",
            "Katana",
            "Scettro",
            "Kusarigama",
            "Balestra"
        ]

        font_nomi_armi = pygame.font.SysFont(
            "arial",
            round(20 * scala_ui)
        )

        # Posizione dei nomi sotto le rispettive icone
        for nome, rettangolo in zip(
            nomi_armi,
            rettangoli_armi_disegno
        ):

            testo_nome = font_nomi_armi.render(
                nome,
                True,
                (255, 255, 255)
            )

            schermo.blit(
                testo_nome,
                testo_nome.get_rect(
                    center=(
                        rettangolo.centerx,
                        rettangolo.bottom + round(12 * scala_y)
                    )
                )
            )

        # Pulsante per chiudere la schermata
        rettangolo_chiudi_disegno = pygame.Rect(
            round(rettangolo_chiudi_armi.x * scala_x),
            round(rettangolo_chiudi_armi.y * scala_y),
            round(rettangolo_chiudi_armi.width * scala_ui),
            round(rettangolo_chiudi_armi.height * scala_ui)
        )

        pygame.draw.rect(
            schermo,
            (90, 45, 45),
            rettangolo_chiudi_disegno
        )

        pygame.draw.rect(
            schermo,
            (220, 220, 220),
            rettangolo_chiudi_disegno,
            round(2 * scala_ui)
        )

        font_x = pygame.font.SysFont(
            "arial",
            round(30 * scala_ui)
        )

        testo_chiudi = font_x.render(
            "X",
            True,
            (255, 255, 255)
        )

        schermo.blit(
            testo_chiudi,
            testo_chiudi.get_rect(
                center=rettangolo_chiudi_disegno.center
            )
        )

    # Schermata degli achievement
    if schermata_achievement:

        # Fattore di ridimensionamento dell'interfaccia
        scala_ui = min(scala_x, scala_y)

        # Oscuramento dello schermo
        overlay_achievement = pygame.Surface(
            (larg, alt),
            pygame.SRCALPHA
        )

        overlay_achievement.fill((0, 0, 0, 190))
        schermo.blit(overlay_achievement, (0, 0))

        # Pannello principale
        pannello_achievement = pygame.Rect(
            round(80 * scala_x),
            round(60 * scala_y),
            round(800 * scala_x),
            round(520 * scala_y)
        )

        pygame.draw.rect(
            schermo,
            (30, 30, 40),
            pannello_achievement,
            border_radius=12
        )

        # Bordo del pannello
        pygame.draw.rect(
            schermo,
            (180, 160, 110),
            pannello_achievement,
            max(1, round(3 * scala_ui)),
            border_radius=12
        )

        # Titolo della schermata
        font_titolo_achievement = pygame.font.SysFont(
            "arial",
            round(36 * scala_ui),
            bold=True
        )

        testo_titolo_achievement = font_titolo_achievement.render(
            "BACHECA DEGLI ACHIEVEMENT",
            True,
            (255, 255, 255)
        )

        schermo.blit(
            testo_titolo_achievement,
            testo_titolo_achievement.get_rect(
                center=(
                    larg // 2,
                    round(115 * scala_y)
                )
            )
        )

        # Testo introduttivo
        font_testo_achievement = pygame.font.SysFont(
            "arial",
            round(23 * scala_ui)
        )

        testo_introduttivo = font_testo_achievement.render(
            "Consulta i tuoi obiettivi e scopri come completarli.",
            True,
            (210, 210, 210)
        )

        schermo.blit(
            testo_introduttivo,
            testo_introduttivo.get_rect(
                center=(
                    larg // 2,
                    round(170 * scala_y)
                )
            )
        )

        # Conteggio degli achievement completati
        numero_achievement_completati = len(achievement_sbloccati)

        # Testo del conteggio
        font_conteggio_achievement = pygame.font.SysFont(
            "arial",
            round(19 * scala_ui),
            bold=True
        )

        testo_conteggio_achievement = font_conteggio_achievement.render(
            f"Completati: {numero_achievement_completati}/{len(achievement_disponibili)}",
            True,
            (230, 195, 110)
        )

        schermo.blit(
            testo_conteggio_achievement,
            testo_conteggio_achievement.get_rect(
                center=(
                    larg // 2,
                    round(198 * scala_y)
                )
            )
        )


        # Area dedicata alla lista degli achievement
        area_lista_achievement = pygame.Rect(
            round(100 * scala_x),
            round(220 * scala_y),
            round(760 * scala_x),
            round(288 * scala_y)
        )

        # Conservazione dell'area di disegno precedente
        clip_precedente = schermo.get_clip()

        # Limitazione del disegno all'area della lista
        schermo.set_clip(area_lista_achievement)

        # Font dei nomi
        font_nome_achievement = pygame.font.SysFont(
            "arial",
            round(17 * scala_ui),
            bold=True
        )

        # Font delle descrizioni
        font_descrizione_achievement = pygame.font.SysFont(
            "arial",
            round(14 * scala_ui)
        )

        # Font delle categorie e degli stati
        font_stato_achievement = pygame.font.SysFont(
            "arial",
            round(13 * scala_ui),
            bold=True
        )

        # Disegno degli achievement visibili
        for indice in range(
            indice_scroll_achievement,
            min(
                indice_scroll_achievement + achievement_visibili,
                len(achievement_disponibili)
            )
        ):

            # Recupero dell'achievement
            achievement = achievement_disponibili[indice]

            # Controllo dello stato
            completato = achievement["id"] in achievement_sbloccati

            # Posizione della riga
            posizione_y = (
                220
                + (indice - indice_scroll_achievement) * 48
            )

            # Rettangolo della riga
            rettangolo_achievement = pygame.Rect(
                round(100 * scala_x),
                round(posizione_y * scala_y),
                round(760 * scala_x),
                round(44 * scala_y)
            )

            # Colore della riga
            if completato:
                colore_sfondo = (45, 75, 55)
                colore_bordo = (115, 180, 110)
                colore_testo = (255, 255, 255)
                colore_stato = (145, 220, 135)

            else:
                colore_sfondo = (45, 45, 58)
                colore_bordo = (85, 85, 100)
                colore_testo = (220, 220, 220)
                colore_stato = (175, 175, 185)

            # Sfondo della riga
            pygame.draw.rect(
                schermo,
                colore_sfondo,
                rettangolo_achievement,
                border_radius=6
            )

            # Bordo della riga
            pygame.draw.rect(
                schermo,
                colore_bordo,
                rettangolo_achievement,
                max(1, round(2 * scala_ui)),
                border_radius=6
            )

            # Icona dell'achievement
            # Rettangolo dell'icona
            rettangolo_icona = pygame.Rect(
                round(108 * scala_x),
                round((posizione_y + 5) * scala_y),
                round(34 * scala_ui),
                round(34 * scala_ui)
            )
            icona_achievement = icone_achievement[achievement["id"]]

            # Ridimensionamento dell'icona
            icona_scalata = pygame.transform.smoothscale(
                icona_achievement,
                (
                    round(34 * scala_ui),
                    round(34 * scala_ui)
                )
            )

            # Oscuramento delle icone ancora bloccate
            if not completato:
                icona_scalata = icona_scalata.copy()
                icona_scalata.set_alpha(90)

            # Disegno dell'icona
            schermo.blit(
                icona_scalata,
                rettangolo_icona
            )

            # Nome dell'achievement
            testo_nome = font_nome_achievement.render(
                achievement["nome"],
                True,
                colore_testo
            )

            schermo.blit(
                testo_nome,
                (
                    round(153 * scala_x),
                    round((posizione_y + 4) * scala_y)
                )
            )

            # Descrizione dell'achievement
            testo_descrizione = font_descrizione_achievement.render(
                achievement["descrizione"],
                True,
                (195, 195, 205)
            )

            schermo.blit(
                testo_descrizione,
                (
                    round(153 * scala_x),
                    round((posizione_y + 24) * scala_y)
                )
            )

            # Categoria dell'achievement
            testo_categoria = font_stato_achievement.render(
                achievement["categoria"],
                True,
                (200, 190, 160)
            )

            schermo.blit(
                testo_categoria,
                testo_categoria.get_rect(
                    topright=(
                        round(850 * scala_x),
                        round((posizione_y + 5) * scala_y)
                    )
                )
            )

            # Stato dell'achievement
            stato = "COMPLETATO" if completato else "BLOCCATO"

            testo_stato = font_stato_achievement.render(
                stato,
                True,
                colore_stato
            )

            schermo.blit(
                testo_stato,
                testo_stato.get_rect(
                    topright=(
                        round(850 * scala_x),
                        round((posizione_y + 24) * scala_y)
                    )
                )
            )

        # Ripristino dell'area di disegno
        schermo.set_clip(clip_precedente)

        # Indicatore dello scorrimento
        if len(achievement_disponibili) > achievement_visibili:

            testo_scorrimento = font_stato_achievement.render(
                "Usa la rotellina del mouse per scorrere",
                True,
                (165, 165, 175)
            )

            schermo.blit(
                testo_scorrimento,
                testo_scorrimento.get_rect(
                    center=(
                        larg // 2,
                        round(525 * scala_y)
                    )
                )
            )


        # Indicazione per chiudere la schermata
        font_chiusura_achievement = pygame.font.SysFont(
            "arial",
            round(20 * scala_ui)
        )

        testo_chiusura_achievement = font_chiusura_achievement.render(
            "Premi ESC per tornare all'hub",
            True,
            (180, 180, 180)
        )

        schermo.blit(
            testo_chiusura_achievement,
            testo_chiusura_achievement.get_rect(
                center=(
                    larg // 2,
                    round(545 * scala_y)
                )
            )
        )

    # Schermata delle statistiche
    if schermata_statistiche:

        # Fattore di ridimensionamento dell'interfaccia
        scala_ui = min(scala_x, scala_y)

        # Oscuramento dello schermo
        overlay_statistiche = pygame.Surface(
            (larg, alt),
            pygame.SRCALPHA
        )

        overlay_statistiche.fill((0, 0, 0, 190))
        schermo.blit(overlay_statistiche, (0, 0))

        # Pannello principale
        pannello_statistiche = pygame.Rect(
            round(80 * scala_x),
            round(60 * scala_y),
            round(800 * scala_x),
            round(520 * scala_y)
        )

        pygame.draw.rect(
            schermo,
            (30, 30, 40),
            pannello_statistiche,
            border_radius=12
        )

        # Bordo del pannello
        pygame.draw.rect(
            schermo,
            (100, 160, 190),
            pannello_statistiche,
            max(1, round(3 * scala_ui)),
            border_radius=12
        )

        # Titolo della schermata
        font_titolo_statistiche = pygame.font.SysFont(
            "arial",
            round(36 * scala_ui),
            bold=True
        )

        testo_titolo_statistiche = font_titolo_statistiche.render(
            "STATISTICHE GENERALI",
            True,
            (255, 255, 255)
        )

        schermo.blit(
            testo_titolo_statistiche,
            testo_titolo_statistiche.get_rect(
                center=(
                    larg // 2,
                    round(115 * scala_y)
                )
            )
        )

        # Testo introduttivo
        font_descrizione_statistiche = pygame.font.SysFont(
            "arial",
            round(21 * scala_ui)
        )

        testo_descrizione_statistiche = font_descrizione_statistiche.render(
            "I tuoi risultati complessivi nel corso delle partite.",
            True,
            (190, 195, 205)
        )

        schermo.blit(
            testo_descrizione_statistiche,
            testo_descrizione_statistiche.get_rect(
                center=(
                    larg // 2,
                    round(155 * scala_y)
                )
            )
        )

        # Elenco delle statistiche
        elenco_statistiche = [
            ("Eliminazioni totali", statistiche_achievement["uccisioni_totali"]),
            ("Nemici speciali eliminati", statistiche_achievement["uccisioni_speciali"]),
            ("Sfere EXP raccolte", statistiche_achievement["sfere_exp_raccolte"]),
            ("Calamite raccolte", statistiche_achievement["calamite_raccolte"]),
            ("Pozioni raccolte", statistiche_achievement["pozioni_raccolte"]),
            ("Partite giocate", statistiche_achievement["partite_giocate"]),
            ("Partite vinte", statistiche_achievement["vittorie"]),
            ("Tempo totale giocato", statistiche_achievement["tempo_totale"])
        ]

        # Font delle statistiche
        font_nome_statistica = pygame.font.SysFont(
            "arial",
            round(19 * scala_ui)
        )

        font_valore_statistica = pygame.font.SysFont(
            "arial",
            round(21 * scala_ui),
            bold=True
        )

        # Disegno delle singole statistiche
        for indice, (nome, valore) in enumerate(elenco_statistiche):

            posizione_y = 185 + indice * 38

            rettangolo_statistica = pygame.Rect(
                round(130 * scala_x),
                round(posizione_y * scala_y),
                round(700 * scala_x),
                round(34 * scala_y)
            )

            # Sfondo della statistica
            pygame.draw.rect(
                schermo,
                (45, 48, 60),
                rettangolo_statistica,
                border_radius=6
            )

            # Nome della statistica
            testo_nome_statistica = font_nome_statistica.render(
                nome,
                True,
                (225, 225, 230)
            )

            schermo.blit(
                testo_nome_statistica,
                testo_nome_statistica.get_rect(
                    midleft=(
                        round(150 * scala_x),
                        rettangolo_statistica.centery
                    )
                )
            )

            # Formattazione del tempo in ore, minuti e secondi
            if nome == "Tempo totale giocato":

                ore = valore // 3600
                minuti = (valore % 3600) // 60
                secondi = valore % 60

                valore_visualizzato = f"{ore:02}:{minuti:02}:{secondi:02}"

            else:
                valore_visualizzato = f"{valore:,}".replace(",", ".")

            # Valore della statistica
            testo_valore_statistica = font_valore_statistica.render(
                valore_visualizzato,
                True,
                (120, 200, 230)
            )

            schermo.blit(
                testo_valore_statistica,
                testo_valore_statistica.get_rect(
                    midright=(
                        round(810 * scala_x),
                        rettangolo_statistica.centery
                    )
                )
            )

        # Indicazione per chiudere la schermata
        font_chiusura_statistiche = pygame.font.SysFont(
            "arial",
            round(20 * scala_ui)
        )

        testo_chiusura_statistiche = font_chiusura_statistiche.render(
            "Premi ESC per tornare all'hub",
            True,
            (180, 180, 180)
        )

        schermo.blit(
            testo_chiusura_statistiche,
            testo_chiusura_statistiche.get_rect(
                center=(
                    larg // 2,
                    round(545 * scala_y)
                )
            )
        )

    # Ripristino della superficie principale
    schermo = schermo_principale

    # Disegno diretto dell'interfaccia alla risoluzione della finestra
    schermo.blit(superficie_interfaccia, (0, 0))

    # Disegno diretto della barra HP sulla finestra principale

    # Dimensioni della barra
    x_hp = round(20 * scala_x)
    y_hp = round(20 * scala_y)
    larghezza_hp = round(300 * scala_x)
    altezza_hp = round(22 * scala_y)

    # Calcolo della salute disponibile
    percentuale_hp = salute_giocatore / salute_massima
    percentuale_hp = max(0, min(percentuale_hp, 1))

    # Sfondo della barra HP
    pygame.draw.rect(
        schermo,
        (60, 60, 60),
        (x_hp, y_hp, larghezza_hp, altezza_hp)
    )

    # Parte rossa della barra HP
    pygame.draw.rect(
        schermo,
        (200, 40, 40),
        (
            x_hp,
            y_hp,
            round(larghezza_hp * percentuale_hp),
            altezza_hp
        )
    )

    # Bordo della barra HP
    pygame.draw.rect(
        schermo,
        (20, 20, 20),
        (x_hp, y_hp, larghezza_hp, altezza_hp),
        2
    )

    # Valore numerico della salute
    testo_hp = pygame.font.SysFont(None, round(24 * scala_y)).render(
        f"{round(salute_giocatore)}/{round(salute_massima)}",
        True,
        (255, 255, 255)
    )

    schermo.blit(
        testo_hp,
        testo_hp.get_rect(
            center=(x_hp + larghezza_hp // 2, y_hp + altezza_hp // 2)
        )
    )



    # Schermata di pausa
    if schermata_pausa:

        scala_ui = min(scala_x, scala_y)

        # Oscuramento dello schermo
        overlay_pausa = pygame.Surface(
            (larg, alt),
            pygame.SRCALPHA
        )
        overlay_pausa.fill((0, 0, 0, 175))
        schermo.blit(overlay_pausa, (0, 0))

        # Pannello principale
        pannello_pausa = pygame.Rect(
            round(300 * scala_x),
            round(100 * scala_y),
            round(360 * scala_x),
            round(440 * scala_y)
        )

        pygame.draw.rect(
            schermo,
            (30, 30, 40),
            pannello_pausa,
            border_radius=12
        )

        pygame.draw.rect(
            schermo,
            (180, 160, 110),
            pannello_pausa,
            max(1, round(3 * scala_ui)),
            border_radius=12
        )

        # Titolo
        if schermata_impostazioni:
            titolo_pausa = "IMPOSTAZIONI"
        else:
            titolo_pausa = "PAUSA"

        font_titolo_pausa = pygame.font.SysFont(
            "arial",
            round(34 * scala_ui),
            bold=True
        )

        testo_titolo_pausa = font_titolo_pausa.render(
            titolo_pausa,
            True,
            (255, 255, 255)
        )

        schermo.blit(
            testo_titolo_pausa,
            testo_titolo_pausa.get_rect(
            center=(larg // 2, round(155 * scala_y))
            )
        )

        # Schermata delle impostazioni
        if schermata_impostazioni:


            # Impostazioni audio
            font_descrizione = pygame.font.SysFont(
                "arial",
                round(20 * scala_ui)
            )

            font_valore_volume = pygame.font.SysFont(
                "arial",
                round(19 * scala_ui),
                bold=True
            )

            # Elenco delle barre audio
            impostazioni_audio = [
                ("Volume generale", volume_generale, rettangolo_slider_generale),
                ("Volume musica", volume_musica, rettangolo_slider_musica),
                ("Volume effetti", volume_effetti, rettangolo_slider_effetti)
            ]

            # Disegno delle tre barre
            for nome, valore, rettangolo in impostazioni_audio:

                # Nome dell'impostazione
                testo_nome = font_descrizione.render(
                    nome,
                    True,
                    (230, 230, 230)
                )

                schermo.blit(
                    testo_nome,
                    testo_nome.get_rect(
                        center=(
                            round(480 * scala_x),
                            round((rettangolo.centery - 25) * scala_y)
                        )
                    )
                )

                # Rettangolo della barra ridimensionato
                rettangolo_disegno = pygame.Rect(
                    round(rettangolo.x * scala_x),
                    round(rettangolo.y * scala_y),
                    round(rettangolo.width * scala_x),
                    round(rettangolo.height * scala_y)
                )

                # Sfondo della barra
                pygame.draw.rect(
                    schermo,
                    (65, 65, 75),
                    rettangolo_disegno,
                    border_radius=6
                )

                # Parte riempita in base al volume
                larghezza_riempimento = round(
                    rettangolo_disegno.width * valore / 100
                )

                pygame.draw.rect(
                    schermo,
                    (210, 175, 80),
                    (
                        rettangolo_disegno.x,
                        rettangolo_disegno.y,
                        larghezza_riempimento,
                        rettangolo_disegno.height
                    ),
                    border_radius=6
                )

                # Posizione della manopola
                posizione_manopola_x = (
                    rettangolo_disegno.x + larghezza_riempimento
                )

                # Disegno della manopola
                pygame.draw.circle(
                    schermo,
                    (255, 255, 255),
                    (
                        posizione_manopola_x,
                        rettangolo_disegno.centery
                    ),
                    max(1, round(9 * scala_ui))
                )

                # Percentuale del volume
                testo_valore = font_valore_volume.render(
                    f"{valore}%",
                    True,
                    (255, 255, 255)
                )

                schermo.blit(
                    testo_valore,
                    testo_valore.get_rect(
                        center=(
                            round(610 * scala_x),
                            rettangolo_disegno.centery
                        )
                    )
                )

            # Nome dell'impostazione dei numeri dei danni
            testo_numeri_danno = font_descrizione.render(
                "Mostra numeri dei danni",
                True,
                (230, 230, 230)
            )

            schermo.blit(
                testo_numeri_danno,
                testo_numeri_danno.get_rect(
                    center=(
                        round(480 * scala_x),
                        round(425 * scala_y)
                    )
                )
            )

            # Rettangolo del pulsante ridimensionato
            rettangolo_toggle_disegno = pygame.Rect(
                round(
                    rettangolo_toggle_numeri_danno.x * scala_x
                ),
                round(
                    rettangolo_toggle_numeri_danno.y * scala_y
                ),
                round(
                    rettangolo_toggle_numeri_danno.width * scala_x
                ),
                round(
                    rettangolo_toggle_numeri_danno.height * scala_y
                )
            )

            # Colore in base allo stato
            if mostra_numeri_danno:
                colore_toggle = (65, 130, 75)
                testo_toggle = "ON"
            else:
                colore_toggle = (100, 65, 65)
                testo_toggle = "OFF"

            # Disegno del pulsante
            pygame.draw.rect(
                schermo,
                colore_toggle,
                rettangolo_toggle_disegno,
                border_radius=6
            )

            # Testo del pulsante
            testo_toggle_render = font_valore_volume.render(
                testo_toggle,
                True,
                (255, 255, 255)
            )

            schermo.blit(
                testo_toggle_render,
                testo_toggle_render.get_rect(
                    center=rettangolo_toggle_disegno.center
                )
            )

            pulsanti_da_disegnare = [
                ("INDIETRO", rettangolo_indietro_impostazioni)
            ]

        else:
            pulsanti_da_disegnare = pulsanti_pausa

        # Posizione del mouse nelle coordinate dell'interfaccia
        posizione_mouse = pygame.mouse.get_pos()

        posizione_mouse_interfaccia = (
            round(posizione_mouse[0] * 960 / larg),
            round(posizione_mouse[1] * 640 / alt)
        )

        # Font dei pulsanti
        font_pulsanti_pausa = pygame.font.SysFont(
            "arial",
            round(21 * scala_ui),
            bold=True
        )

        # Disegno dei pulsanti
        for etichetta, rettangolo in pulsanti_da_disegnare:

            rettangolo_disegno = pygame.Rect(
                round(rettangolo.x * scala_x),
                round(rettangolo.y * scala_y),
                round(rettangolo.width * scala_x),
                round(rettangolo.height * scala_y)
            )

            # Evidenziazione al passaggio del mouse
            if rettangolo.collidepoint(posizione_mouse_interfaccia):
                colore_pulsante = (105, 95, 75)
                colore_bordo = (255, 215, 120)
            else:
                colore_pulsante = (55, 55, 70)
                colore_bordo = (180, 160, 110)

            # Sfondo
            pygame.draw.rect(
                schermo,
                colore_pulsante,
                rettangolo_disegno,
                border_radius=8
            )

            # Bordo
            pygame.draw.rect(
                schermo,
                colore_bordo,
                rettangolo_disegno,
                max(1, round(2 * scala_ui)),
                border_radius=8
            )

            # Testo
            testo_pulsante = font_pulsanti_pausa.render(
                etichetta,
                True,
                (255, 255, 255)
            )

            schermo.blit(
                testo_pulsante,
                testo_pulsante.get_rect(
                    center=rettangolo_disegno.center
                )
            )


    # Schermata di level-up
    if schermata_level_up:

        scala_ui = min(scala_x, scala_y)

        # Oscuramento dello schermo
        overlay_level_up = pygame.Surface(
            (larg, alt),
            pygame.SRCALPHA
        )
        overlay_level_up.fill((0, 0, 0, 190))
        schermo.blit(overlay_level_up, (0, 0))

        # Pannello principale
        pannello_level_up = pygame.Rect(
            round(80 * scala_x),
            round(90 * scala_y),
            round(800 * scala_x),
            round(460 * scala_y)
        )

        pygame.draw.rect(
            schermo,
            (30, 30, 40),
            pannello_level_up,
            border_radius=12
        )

        pygame.draw.rect(
            schermo,
            (180, 160, 110),
            pannello_level_up,
            max(1, round(3 * scala_ui)),
            border_radius=12
        )

        # Titolo della schermata
        font_titolo_level_up = pygame.font.SysFont(
            "arial",
            round(34 * scala_ui),
            bold=True
        )

        testo_titolo_level_up = font_titolo_level_up.render(
            "SCEGLI UN POTENZIAMENTO",
            True,
            (255, 255, 255)
        )

        schermo.blit(
            testo_titolo_level_up,
            testo_titolo_level_up.get_rect(
                center=(larg // 2, round(150 * scala_y))
            )
        )

        # Font dei testi delle carte
        font_nome_carta = pygame.font.SysFont(
            "arial",
            round(23 * scala_ui),
            bold=True
        )

        font_rarita_carta = pygame.font.SysFont(
            "arial",
            round(19 * scala_ui),
            bold=True
        )

        font_descrizione_carta = pygame.font.SysFont(
            "arial",
            round(17 * scala_ui)
        )

        font_valore_carta = pygame.font.SysFont(
            "arial",
            round(21 * scala_ui),
            bold=True
        )

        # Posizione del mouse
        posizione_mouse = pygame.mouse.get_pos()

        # Disegno delle tre carte
        for carta, rettangolo in zip(
            carte_level_up,
            rettangoli_carte
        ):

            # Rettangolo ridimensionato
            rettangolo_disegno = pygame.Rect(
                round(rettangolo.x * scala_x),
                round(rettangolo.y * scala_y),
                round(rettangolo.width * scala_x),
                round(rettangolo.height * scala_y)
            )

            # Controllo del passaggio del mouse
            mouse_sopra = rettangolo_disegno.collidepoint(
                posizione_mouse
            )

            # Sfondo della carta
            if mouse_sopra:
                colore_sfondo_carta = (65, 65, 85)
                colore_bordo_carta = (255, 255, 255)
            else:
                colore_sfondo_carta = (40, 40, 55)
                colore_bordo_carta = carta["colore"]

            pygame.draw.rect(
                schermo,
                colore_sfondo_carta,
                rettangolo_disegno,
                border_radius=10
            )

            # Bordo della carta
            pygame.draw.rect(
                schermo,
                colore_bordo_carta,
                rettangolo_disegno,
                max(1, round((5 if mouse_sopra else 3) * scala_ui)),
                border_radius=10
            )

            # Nome della carta
            testo_nome_carta = font_nome_carta.render(
                carta["nome"],
                True,
                (255, 255, 255)
            )

            schermo.blit(
                testo_nome_carta,
                testo_nome_carta.get_rect(
                    center=(
                        rettangolo_disegno.centerx,
                        rettangolo_disegno.y + round(55 * scala_y)
                    )
                )
            )

            # Rarità della carta
            testo_rarita_carta = font_rarita_carta.render(
                carta["rarita"].upper(),
                True,
                carta["colore"]
            )

            schermo.blit(
                testo_rarita_carta,
                testo_rarita_carta.get_rect(
                    center=(
                        rettangolo_disegno.centerx,
                        rettangolo_disegno.y + round(100 * scala_y)
                    )
                )
            )

            # Descrizione della carta
            parole = carta["descrizione"].split()
            righe_descrizione = []
            riga_corrente = ""

            for parola in parole:

                prova = riga_corrente + parola + " "

                if font_descrizione_carta.size(prova)[0] > round(180 * scala_x):
                    righe_descrizione.append(riga_corrente.strip())
                    riga_corrente = parola + " "
                else:
                    riga_corrente = prova

            if riga_corrente:
                righe_descrizione.append(riga_corrente.strip())

            # Disegno delle righe della descrizione
            for indice, riga in enumerate(righe_descrizione):

                testo_descrizione = font_descrizione_carta.render(
                    riga,
                    True,
                    (210, 210, 210)
                )

                schermo.blit(
                    testo_descrizione,
                    testo_descrizione.get_rect(
                        center=(
                            rettangolo_disegno.centerx,
                            rettangolo_disegno.y
                            + round((155 + indice * 25) * scala_y)
                        )
                    )
                )

            # Valore del potenziamento
            testo_valore_carta = font_valore_carta.render(
                f"+{carta['valore']}",
                True,
                (255, 255, 255)
            )

            schermo.blit(
                testo_valore_carta,
                testo_valore_carta.get_rect(
                    center=(
                        rettangolo_disegno.centerx,
                        rettangolo_disegno.bottom - round(40 * scala_y)
                    )
                )
            )

        # Disegno dei pulsanti REROLL
        font_reroll = pygame.font.SysFont(
            "arial",
            round(16 * scala_ui),
            bold=True
        )

        for rettangolo in rettangoli_reroll:

            # Ridimensionamento del pulsante
            rettangolo_disegno = pygame.Rect(
                round(rettangolo.x * scala_x),
                round(rettangolo.y * scala_y),
                round(rettangolo.width * scala_x),
                round(rettangolo.height * scala_y)
            )

            # Colore in base ai reroll disponibili
            if reroll_rimanenti > 0:
                colore_pulsante = (100, 75, 35)
                colore_bordo = (255, 195, 45)
            else:
                colore_pulsante = (55, 55, 60)
                colore_bordo = (100, 100, 100)

            # Sfondo del pulsante
            pygame.draw.rect(
                schermo,
                colore_pulsante,
                rettangolo_disegno,
                border_radius=6
            )

            # Bordo del pulsante
            pygame.draw.rect(
                schermo,
                colore_bordo,
                rettangolo_disegno,
                2,
                border_radius=6
            )

            # Testo del pulsante con reroll rimanenti
            testo_reroll = font_reroll.render(
                f"REROLL ({reroll_rimanenti})",
                True,
                (255, 255, 255)
            )

            schermo.blit(
                testo_reroll,
                testo_reroll.get_rect(
                    center=rettangolo_disegno.center
                )
            )

    # Aggiornamento della finestra
    pygame.display.flip()
    
# Chiusura di Pygame
pygame.quit()
