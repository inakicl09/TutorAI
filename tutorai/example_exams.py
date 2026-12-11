"""Example multiple-choice exams for the showcase site, so the person being
shown TutorAI sees the exam features already in use instead of empty
screens: every sample teacher gets EXAMS_PER_TEACHER published exams on
their biggest classes, and most of those classes' students have already
taken them, with varied scores. That fills the teacher's per-question
results and the students' *Exámenes* and *Tarjetas* (one flashcard per
wrong answer, created by exams.submit_test as usual).

Hand-written questions, no LLM calls, and deterministic: the same exams,
answers and scores on every boot, like seed_test_data's demo data. Only
the showcase calls seed_example_exams (from app.py's prepare_demo_data);
the full demo stays as it was. Safe to re-run: an exam that already
exists is left alone.
"""

import random

from tutorai import db, exams

EXAMS_PER_TEACHER = 2
# Share of a class's students who have already taken the exam.
SHARE_WHO_TOOK_IT = 0.7


def _q(text: str, a: str, b: str, c: str, d: str, correct: str) -> dict:
    return {
        "question_text": text,
        "option_a": a,
        "option_b": b,
        "option_c": c,
        "option_d": d,
        "correct_option": correct,
    }


# subject -> (exam title, questions). Kept to what a sample teacher's
# biggest classes need; a class whose subject isn't here gets no exam.
EXAMPLE_EXAMS: dict[str, tuple[str, list[dict]]] = {
    "Geografía e Historia": ("Prehistoria, Antigüedad y relieve", [
        _q("¿Qué periodo de la Prehistoria comienza con la agricultura y la ganadería?",
           "Paleolítico", "Neolítico", "Edad de los Metales", "Edad Media", "B"),
        _q("¿Cuál es el río más largo de la península ibérica?",
           "Ebro", "Guadalquivir", "Tajo", "Duero", "C"),
        _q("¿En qué continente se encuentra Egipto?",
           "Asia", "Europa", "África", "Oceanía", "C"),
        _q("¿Cómo se llama la línea imaginaria que divide la Tierra en hemisferio norte y sur?",
           "Meridiano de Greenwich", "Ecuador", "Trópico de Cáncer", "Círculo polar ártico", "B"),
        _q("¿Qué civilización construyó las pirámides de Guiza?",
           "Romana", "Griega", "Egipcia", "Mesopotámica", "C"),
    ]),
    "Educación en Valores Cívicos y Éticos": ("Derechos humanos y convivencia", [
        _q("¿En qué año se aprobó la Declaración Universal de los Derechos Humanos?",
           "1789", "1948", "1978", "2000", "B"),
        _q("¿Qué organización internacional aprobó esa Declaración?",
           "La Unión Europea", "La ONU", "La OTAN", "El Consejo de Europa", "B"),
        _q("¿Qué es la empatía?",
           "Imponer tu opinión", "Ponerse en el lugar de otra persona",
           "No mostrar emociones", "Competir con los demás", "B"),
        _q("¿Cuál es la norma de mayor rango en España?",
           "Un decreto", "Una ley autonómica", "La Constitución de 1978",
           "Una ordenanza municipal", "C"),
        _q("¿Qué deberías hacer si ves que acosan a un compañero?",
           "Ignorarlo", "Grabarlo y compartirlo",
           "Contárselo a un profesor o a un adulto de confianza",
           "Unirte para no ser el siguiente", "C"),
    ]),
    "Biología y Geología": ("La célula y los seres vivos", [
        _q("¿Cuál es la unidad básica de los seres vivos?",
           "El átomo", "La célula", "El tejido", "El órgano", "B"),
        _q("¿Qué orgánulo realiza la fotosíntesis?",
           "La mitocondria", "El núcleo", "El cloroplasto", "El ribosoma", "C"),
        _q("¿Dónde se encuentra principalmente el ADN de una célula eucariota?",
           "En la membrana", "En el núcleo", "En la pared celular", "En la vacuola", "B"),
        _q("¿Qué tipo de célula NO tiene un núcleo definido?",
           "La procariota", "La eucariota animal", "La eucariota vegetal",
           "La célula de un hongo", "A"),
        _q("¿Qué gas desprenden las plantas al hacer la fotosíntesis?",
           "Dióxido de carbono", "Oxígeno", "Nitrógeno", "Metano", "B"),
    ]),
    "Cultura Clásica": ("Mitología y Grecia antigua", [
        _q("¿Quién era el rey de los dioses en la mitología griega?",
           "Poseidón", "Hades", "Zeus", "Apolo", "C"),
        _q("¿Cómo llamaban los romanos a Zeus?",
           "Marte", "Júpiter", "Neptuno", "Mercurio", "B"),
        _q("¿Qué poema de Homero narra el regreso de Ulises a Ítaca?",
           "La Ilíada", "La Odisea", "La Eneida", "Las Metamorfosis", "B"),
        _q("¿En qué ciudad griega nació la democracia?",
           "Esparta", "Atenas", "Corinto", "Tebas", "B"),
        _q("¿Cada cuántos años se celebraban los Juegos Olímpicos en la Antigua Grecia?",
           "Cada 2 años", "Cada 3 años", "Cada 4 años", "Cada 5 años", "C"),
    ]),
    "Educación Plástica, Visual y Audiovisual": ("El color y el dibujo geométrico", [
        _q("¿Cuáles son los colores primarios de la síntesis sustractiva (pigmentos)?",
           "Rojo, verde y azul", "Cian, magenta y amarillo",
           "Naranja, verde y violeta", "Blanco, gris y negro", "B"),
        _q("¿Qué color se obtiene al mezclar los pigmentos amarillo y cian?",
           "Verde", "Rojo", "Violeta", "Naranja", "A"),
        _q("¿Cómo se llaman los colores opuestos en el círculo cromático?",
           "Análogos", "Complementarios", "Primarios", "Neutros", "B"),
        _q("¿Qué instrumento se usa para trazar circunferencias?",
           "La escuadra", "El cartabón", "El compás", "El transportador", "C"),
        _q("¿Cuántos grados tiene un ángulo recto?",
           "45°", "90°", "180°", "360°", "B"),
    ]),
    "Física y Química": ("La materia y sus cambios", [
        _q("¿Cuál es la unidad de masa en el Sistema Internacional?",
           "El gramo", "El kilogramo", "La libra", "El newton", "B"),
        _q("¿Cómo se llama el paso de sólido a líquido?",
           "Solidificación", "Fusión", "Sublimación", "Condensación", "B"),
        _q("¿Cuál es la fórmula química del agua?",
           "CO₂", "H₂O", "O₂", "NaCl", "B"),
        _q("Un coche recorre 120 km en 2 horas. ¿Cuál es su velocidad media?",
           "240 km/h", "60 km/h", "122 km/h", "30 km/h", "B"),
        _q("¿Cuál de estos es un cambio químico?",
           "Romper un papel", "Fundir hielo", "Quemar madera",
           "Disolver azúcar en agua", "C"),
    ]),
    "Educación Física": ("Salud y condición física", [
        _q("¿Para qué sirve el calentamiento antes de hacer ejercicio?",
           "Para cansarse antes", "Para preparar el cuerpo y prevenir lesiones",
           "Para sustituir los estiramientos finales", "No sirve para nada", "B"),
        _q("¿Cuál de estas es una cualidad física básica?",
           "La simpatía", "La resistencia", "La puntualidad", "La memoria", "B"),
        _q("¿Dónde se puede tomar el pulso con facilidad?",
           "En el codo", "En la muñeca", "En la rodilla", "En el tobillo", "B"),
        _q("¿Cuántos jugadores de un equipo de baloncesto están a la vez en la pista?",
           "4", "5", "6", "7", "B"),
        _q("¿Qué nutrientes son la principal fuente de energía para hacer deporte?",
           "Los hidratos de carbono", "Las vitaminas", "Los minerales", "El agua", "A"),
    ]),
    "Lengua Castellana y Literatura": ("Gramática y literatura", [
        _q("¿Qué tipo de palabra es «rápidamente»?",
           "Adjetivo", "Adverbio", "Verbo", "Sustantivo", "B"),
        _q("En «Los alumnos leen un libro», ¿cuál es el sujeto?",
           "un libro", "leen", "Los alumnos", "libro", "C"),
        _q("¿Qué figura literaria hay en «Tus dientes son perlas»?",
           "Metáfora", "Hipérbole", "Personificación", "Anáfora", "A"),
        _q("¿Cuál de estas palabras es aguda?",
           "Árbol", "Camión", "Lápiz", "Música", "B"),
        _q("¿Quién escribió Don Quijote de la Mancha?",
           "Lope de Vega", "Miguel de Cervantes", "Garcilaso de la Vega",
           "Federico García Lorca", "B"),
    ]),
    "Lengua Extranjera (Inglés)": ("Grammar and vocabulary", [
        _q("Choose the correct form: «She ___ to school every day.»",
           "go", "goes", "going", "gone", "B"),
        _q("What is the past simple of «buy»?",
           "buyed", "bought", "brought", "buys", "B"),
        _q("«There ___ some apples on the table.»",
           "is", "are", "am", "be", "B"),
        _q("Which word is the opposite of «cheap»?",
           "expensive", "small", "easy", "early", "A"),
        _q("«I'm good ___ playing football.»",
           "in", "on", "at", "for", "C"),
    ]),
    "Economía": ("Conceptos básicos de economía", [
        _q("¿Qué es la inflación?",
           "Una bajada general de los precios", "Una subida general y continuada de los precios",
           "El aumento del empleo", "El pago de impuestos", "B"),
        _q("Si el precio de un bien sube, normalmente su demanda…",
           "sube", "baja", "no cambia", "desaparece", "B"),
        _q("¿Qué mide el PIB?",
           "El valor de los bienes y servicios finales producidos en un país en un periodo",
           "La deuda pública", "El dinero que emite el banco central",
           "El número de empresas de un país", "A"),
        _q("¿Cuál es la moneda oficial de España?",
           "La peseta", "El euro", "El dólar", "La libra", "B"),
        _q("¿Qué es el coste de oportunidad?",
           "Lo que cuesta un bien en rebajas",
           "El valor de la mejor alternativa a la que se renuncia",
           "Un impuesto", "El beneficio de una empresa", "B"),
    ]),
    "Historia del Arte": ("Grandes estilos y obras", [
        _q("¿Quién pintó Las Meninas?",
           "Goya", "Velázquez", "El Greco", "Picasso", "B"),
        _q("¿A qué estilo pertenece la catedral de Burgos?",
           "Románico", "Gótico", "Barroco", "Neoclásico", "B"),
        _q("¿Qué obra de Picasso denuncia el bombardeo de una villa vasca en 1937?",
           "Las señoritas de Avignon", "Guernica", "El viejo guitarrista", "La vida", "B"),
        _q("¿Qué es típico de la arquitectura románica?",
           "Arcos apuntados y grandes vidrieras", "Arcos de medio punto y muros gruesos",
           "Estructuras de acero y vidrio", "Cúpulas de hormigón", "B"),
        _q("¿Quién esculpió el David de mármol de Florencia (1501-1504)?",
           "Bernini", "Miguel Ángel", "Donatello", "Rodin", "B"),
    ]),
    "Matemáticas": ("Fracciones, porcentajes y ecuaciones", [
        _q("¿Cuánto es 1/2 + 1/4?",
           "2/6", "3/4", "1/6", "2/4", "B"),
        _q("Resuelve: 2x + 3 = 11",
           "x = 7", "x = 4", "x = 5,5", "x = 8", "B"),
        _q("¿Cuál es el mínimo común múltiplo de 4 y 6?",
           "2", "10", "12", "24", "C"),
        _q("¿Cuánto es el 25 % de 80?",
           "20", "25", "40", "8", "A"),
        _q("¿Cuál de estos números es primo?",
           "9", "15", "13", "21", "C"),
    ]),
    "Matemáticas Académicas": ("Ecuaciones, funciones y trigonometría", [
        _q("¿Cuáles son las soluciones de x² − 5x + 6 = 0?",
           "x = 1 y x = 6", "x = 2 y x = 3", "x = −2 y x = −3", "x = 5 y x = 6", "B"),
        _q("¿Cuál es la pendiente de la recta y = 3x − 2?",
           "−2", "3", "2", "1/3", "B"),
        _q("¿Cuánto vale sen 30°?",
           "1/2", "√3/2", "1", "0", "A"),
        _q("Simplifica √50",
           "5√2", "25√2", "2√5", "10√5", "A"),
        _q("¿Cuánto vale 2⁻³?",
           "−8", "−6", "1/8", "1/6", "C"),
    ]),
    "Música": ("Lenguaje musical e instrumentos", [
        _q("¿Cuántas líneas tiene un pentagrama?",
           "4", "5", "6", "7", "B"),
        _q("¿Cuántas negras caben en una redonda?",
           "2", "3", "4", "8", "C"),
        _q("¿A qué familia de instrumentos pertenece el violín?",
           "Viento madera", "Viento metal", "Cuerda", "Percusión", "C"),
        _q("¿Qué indica el término «forte»?",
           "Tocar despacio", "Tocar fuerte", "Tocar suave", "Repetir", "B"),
        _q("¿Qué compositor escribió Las cuatro estaciones?",
           "Mozart", "Beethoven", "Vivaldi", "Bach", "C"),
    ]),
}


def _classes_by_size(teacher_username: str) -> list[dict]:
    """A teacher's classes with their number of linked students, biggest
    first (ties broken by grade+subject, so the order is stable)."""
    connection = db.get_connection()
    try:
        rows = connection.execute(
            "SELECT t.grade, t.subject, COUNT(l.student_username) AS students "
            "FROM teaching_assignments t LEFT JOIN subject_links l "
            "ON l.teacher_username = t.teacher_username AND l.grade = t.grade "
            "AND l.subject = t.subject WHERE t.teacher_username = ? "
            "GROUP BY t.grade, t.subject ORDER BY students DESC, t.grade, t.subject",
            (teacher_username,),
        )
        return [dict(row) for row in rows]
    finally:
        connection.close()


def _students_in_class(teacher_username: str, grade: str, subject: str) -> list[str]:
    connection = db.get_connection()
    try:
        rows = connection.execute(
            "SELECT student_username FROM subject_links WHERE teacher_username = ? "
            "AND grade = ? AND subject = ? ORDER BY student_username",
            (teacher_username, grade, subject),
        )
        return [row["student_username"] for row in rows]
    finally:
        connection.close()


def _fill_in_answers(test_id: int, teacher_username: str, grade: str, subject: str) -> int:
    """Have most of the class take the exam, each student with their own
    'ability', so scores vary. Returns how many submissions were made."""
    questions = exams.get_test_questions(test_id)
    rng = random.Random(f"{teacher_username}|{grade}|{subject}")
    submitted = 0
    for student_username in _students_in_class(teacher_username, grade, subject):
        if rng.random() > SHARE_WHO_TOOK_IT:
            continue
        ability = rng.uniform(0.35, 0.95)
        answers = {}
        for question in questions:
            if rng.random() < ability:
                answers[question["id"]] = question["correct_option"]
            else:
                wrong = [letter for letter in "ABCD" if letter != question["correct_option"]]
                answers[question["id"]] = rng.choice(wrong)
        exams.submit_test(test_id, student_username, answers)
        submitted += 1
    return submitted


def seed_example_exams(teacher_usernames: list[str]) -> int:
    """Give each teacher up to EXAMS_PER_TEACHER example exams, on their
    biggest classes whose subject has one (at most one exam per subject),
    and fill in most of their students' answers. Returns how many exams
    were created this call; existing ones are left untouched."""
    created = 0
    for teacher_username in teacher_usernames:
        existing = {
            (test["grade"], test["subject"], test["title"])
            for test in exams.list_published_tests_for_teacher(teacher_username)
        }
        chosen_subjects = set()
        for school_class in _classes_by_size(teacher_username):
            if len(chosen_subjects) >= EXAMS_PER_TEACHER:
                break
            subject, grade = school_class["subject"], school_class["grade"]
            if subject not in EXAMPLE_EXAMS or subject in chosen_subjects:
                continue
            if school_class["students"] == 0:
                continue
            chosen_subjects.add(subject)
            title, questions = EXAMPLE_EXAMS[subject]
            if (grade, subject, title) in existing:
                continue
            test_id = exams.publish_test(teacher_username, grade, subject, title, questions)
            _fill_in_answers(test_id, teacher_username, grade, subject)
            created += 1
    return created
