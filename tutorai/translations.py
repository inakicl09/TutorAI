"""UI text in Spanish and English, so students can pick the interface
language. Used by both app.py and tutor.py.
"""

# Shown (in both languages, before any language picker exists) once the
# public test site has closed on its end date -- see project_end.py.
PROJECT_CLOSED_MESSAGE = (
    "**El proyecto de investigación ha terminado.** ¡Gracias por participar! "
    "Todos los datos de esta prueba se han borrado.\n\n"
    "**The research project has ended.** Thank you for taking part! "
    "All data from this test has been deleted."
)

TEXT = {
    "es": {
        "app_title": "TutorAI: tu tutor socrático",
        "language_label": "Idioma",
        "login_tab": "Iniciar sesión",
        "signup_tab": "Crear cuenta",
        "username_label": "Usuario",
        "password_label": "Contraseña",
        "login_button": "Entrar",
        "signup_button": "Crear cuenta",
        "logout_button": "Cerrar sesión",
        "logged_in_as": "Conectado como",
        "login_failed_error": "Usuario o contraseña incorrectos.",
        "signup_username_taken_error": "Ese nombre de usuario ya existe.",
        "signup_missing_fields_error": "Escribe un usuario y una contraseña.",
        "dev_login_warning": (
            "Modo de prueba: inicia sesión como cualquier usuario sin "
            "contraseña. Esto es temporal y debe eliminarse antes de usar "
            "la app de verdad."
        ),
        "dev_login_label": "Usuario (modo de prueba)",
        "public_test_intro": (
            "Bienvenido/a a la versión de prueba de TutorAI. Crea tu cuenta "
            "de alumno (usuario y contraseña, y después tu curso) y empieza "
            "a hablar con Socrates, tu tutor socrático. Tu cuenta y tus "
            "chats se guardan, así que puedes volver cuando quieras."
        ),
        "how_it_works_header": "ℹ️ ¿Cómo funciona TutorAI?",
        "how_it_works_cta": "👉 ¿Primera vez aquí? Lee cómo funciona TutorAI antes de empezar (1 minuto)",
        "new_chat_button": "➕ Nuevo chat",
        "first_chat_prompt": (
            "👇 **Empieza aquí:** pulsa **➕ Nuevo chat** para crear tu primer "
            "chat con Socrates. Después elegirás la asignatura."
        ),
        "choose_subject_prompt": "**¿De qué asignatura quieres hablar?**",
        "go_to_chat_button": "💬 Ir al chat con Socrates",
        "how_it_works_body": """
**Socrates es un tutor socrático.** No te da la respuesta directamente:
te ayuda a llegar a ella con preguntas, como haría un buen profesor.

**Cómo empezar**
1. **Crea tu cuenta** en dos pasos: primero tu usuario y contraseña,
   después tu curso. Tendrás todas las asignaturas de tu curso.
2. Ve a **Chat** (o pulsa **💬 Ir al chat con Socrates** en el *Menú
   principal*), pulsa **➕ Nuevo chat** y elige la asignatura.
3. **Opcional:** en el recuadro de abajo, pulsa **✏️ Añadir** y escribe
   tu objetivo (por ejemplo, "entender las fracciones antes del
   examen"). Socrates lo tendrá en cuenta y te guiará hacia él.
4. Escribe tu duda o el ejercicio en **"Escribe aquí tu pregunta..."**
   y responde a sus preguntas. Cuanto más expliques lo que piensas,
   mejor te podrá guiar.
5. ¿Atascado? Pulsa **💡 Estoy atascado, dame una pista**. Te dará un
   dato, una fórmula o un paso concreto, pero nunca la respuesta final:
   el último paso es tuyo.

Puedes abrir varios chats, uno por cada duda o asignatura, y cambiar
entre ellos en la lista **Tus chats**. Si algo falla, cuéntanoslo con
**🐛 Reportar un error**, en la barra lateral (en el móvil se abre con
el botón de arriba a la izquierda).

**Tus datos**
Tu cuenta y tus chats se guardan, así que puedes volver otro día.
Es una versión de prueba: el organizador puede leer los chats para
mejorar la aplicación, así que no escribas datos personales. Puedes
borrar tu cuenta y tus datos cuando quieras desde el *Menú principal*.

**Cuando termines, rellena el formulario** con el botón
**📝 Rellenar formulario**: es imprescindible para el proyecto. ¡Gracias!
""",
        "signup_username_hint": "Usa un apodo, no tu nombre real.",
        "signup_password_hint": "Usa una contraseña nueva, que no uses en otras webs.",
        "privacy_notice_header": "🔒 Información sobre privacidad (léela antes de crear la cuenta)",
        "privacy_notice_body": """
**¿Quién es responsable?** El alumno o alumna que realiza este proyecto
de investigación escolar en Madrid. Contacto: {contact}.

**¿Para qué se usan tus datos?** Solo para el proyecto de investigación
escolar: comprobar cómo funciona un tutor de inteligencia artificial y
mejorarlo. No se venden ni se usan para publicidad. Los resultados del
proyecto solo se publicarán de forma anónima y agregada, sin que se te
pueda identificar.

**¿Qué datos se recogen?** Tu nombre de usuario, tu curso, las
asignaturas que elijas, tus conversaciones con Socrates y los errores que
reportes. Tu contraseña se guarda cifrada de forma irreversible: nadie
puede verla, ni siquiera el organizador. No escribas datos personales
(nombre real, dirección, teléfono, centro educativo…) en los chats.

**¿Quién puede ver tus conversaciones?** El organizador del proyecto,
para analizarlas. Para generar las respuestas, tus mensajes se envían a
Groq (empresa de EE. UU.). La web está alojada en Streamlit Community
Cloud (EE. UU.) y la copia de seguridad de la base de datos se guarda en
Supabase.

**Base legal:** tu consentimiento (art. 6.1.a del RGPD). Puedes
retirarlo cuando quieras borrando tu cuenta desde el *Menú principal*.

**Menores de 14 años:** necesitan el consentimiento de su madre, padre
o tutor legal (art. 7 de la LOPDGDD).

**¿Cuánto tiempo se guardan?** Solo mientras dure el proyecto: todos
los datos se borrarán automáticamente el **{end_date}** como muy tarde.
Si borras tu cuenta antes, desaparece al momento y de las copias de
seguridad en un máximo de 24 horas.

**Tus derechos:** puedes pedir acceder a tus datos, corregirlos o
borrarlos escribiendo a {contact}, o borrarlos tú mismo desde el *Menú
principal*. Si crees que no se han tratado bien, puedes reclamar ante la
Agencia Española de Protección de Datos (www.aepd.es).

**Inteligencia artificial:** Socrates es una IA y puede equivocarse. Es
una herramienta de estudio y no sustituye a tu profesor.
""",
        "privacy_contact_fallback": "el organizador del proyecto, a través del formulario",
        "consent_research_checkbox": (
            "Acepto que mis datos (usuario, curso, asignaturas y conversaciones) "
            "se recojan y se usen únicamente para este proyecto de investigación "
            "escolar, como explica la información sobre privacidad."
        ),
        "consent_age_checkbox": (
            "Tengo 14 años o más, o mi madre, padre o tutor legal ha dado su "
            "consentimiento para que use esta aplicación."
        ),
        "consent_required_error": "Para crear la cuenta tienes que marcar las dos casillas.",
        "password_hidden_public_test": (
            "En el sitio de prueba las contraseñas solo se guardan de forma "
            "irreversible. Puedes poner una nueva si hace falta."
        ),
        "delete_account_header": "🗑️ Borrar mi cuenta y mis datos",
        "delete_account_body": (
            "Se borrarán tu cuenta y todas tus conversaciones al momento, y de "
            "las copias de seguridad en un máximo de 24 horas. No se puede deshacer."
        ),
        "delete_account_button": "Borrar mi cuenta",
        "delete_account_confirm_button": "Sí, borrar definitivamente",
        "ai_disclaimer": (
            "Estás hablando con una inteligencia artificial: puede equivocarse. "
            "Comprueba lo importante con tu profesor."
        ),
        "signup_step1_caption": "Paso 1 de 2: elige tu usuario y contraseña.",
        "signup_continue_button": "Continuar →",
        "signup_step2_header": "Paso 2 de 2: tu curso",
        "signup_step2_caption": (
            "Hola, **{username}**. Elige tu curso: tendrás todas sus asignaturas "
            "disponibles y Socrates adaptará sus explicaciones a tu nivel."
        ),
        "signup_back_button": "← Volver",
        "showcase_guide_cta": "👉 Empieza aquí: guía de la demostración de TutorAI (2 minutos)",
        "showcase_guide_body": """
**¿Qué es TutorAI?** Un tutor de inteligencia artificial para alumnos de
1º ESO a 2º Bachillerato que sigue el **método socrático**: en vez de dar
la respuesta, guía al alumno con preguntas y, si se atasca, con pistas
(un dato, una fórmula, un paso), pero nunca con la solución final.

Hay tres tipos de cuenta, cada una con su propio asistente de IA:
- 🎓 **Alumno → Socrates** (modelo de IA), el tutor socrático.
- 🧑‍🏫 **Profesor → Logos** (modelo de IA), que ayuda a preparar exámenes y a ver en qué
  fallan los alumnos.
- 🛡️ **Administrador → Artemis** (modelo de IA), que gestiona la plataforma y hace
  cambios cuando se lo pides.

**Cómo entrar:** elige un usuario en cualquiera de las tres listas de
abajo y pulsa **Entrar**. No hace falta contraseña (todas las cuentas de
ejemplo usan 1234). Para cambiar de usuario, pulsa **↩** en la barra
lateral. Al entrar verás una guía de lo que puede hacer ese tipo de
usuario.

**Datos de ejemplo:** 120 alumnos, 10 profesores y un administrador. Cada
alumno tiene ya varias conversaciones con Socrates, y cada profesor dos
exámenes de ejemplo que la mayoría de sus alumnos ya ha hecho (con sus
notas y sus tarjetas de repaso). Esta versión es independiente: puedes
crear, cambiar o borrar lo que quieras sin afectar a ninguna otra.

**Recorrido sugerido (10 minutos)**
1. Entra como **alumno**, ve a **Chat**, pulsa **➕ Nuevo chat** y
   pregunta algo, por ejemplo "No entiendo cómo resolver 2x + 3 = 11".
   Prueba **💡 Estoy atascado, dame una pista** y el **🎯 objetivo**.
2. Entra como **profesor**: en **Supervisar alumnos** verás los chats de
   sus alumnos. En **Logos**, genera un examen tipo test y publícalo, o
   pide un análisis de las dificultades de una clase.
3. Vuelve a entrar como uno de sus alumnos: el examen aparece en
   **Exámenes**, y cada pregunta fallada se convierte en una de sus
   **Tarjetas** de repaso.
4. Entra como **administrador**, gestiona usuarios y clases, y pídele a
   **🤖 Artemis** algo como "crea un alumno de 2º ESO llamado ana_prueba".
""",
        "showcase_login_header": "🔑 Entrar como usuario de ejemplo",
        "showcase_login_caption": (
            "Elige un usuario en cualquiera de las tres listas y pulsa **Entrar**. "
            "No hace falta contraseña."
        ),
        "showcase_students_label": "🎓 Alumnos",
        "showcase_teachers_label": "🧑‍🏫 Profesores",
        "showcase_admins_label": "🛡️ Administrador",
        "showcase_enter_button": "Entrar",
        "ai_model_suffix": "(modelo de IA)",
        "showcase_password_login_header": "O entra con usuario y contraseña, o crea una cuenta nueva",
        "showcase_role_guide_cta": "ℹ️ Guía: qué puedes hacer con esta cuenta",
        "showcase_role_guide_student": """
**Como alumno hablas con Socrates** (modelo de IA), un tutor que te guía con preguntas
en vez de darte la respuesta.
- **Menú principal**: tu curso, tu grupo, tus clases y los anuncios de
  tus profesores.
- **Chat**: pulsa **➕ Nuevo chat**, elige la asignatura y pregunta. Puedes
  fijar un **🎯 objetivo** y pulsar **💡 Estoy atascado, dame una pista**
  si te atascas.
- **Ejercicios**: los ejercicios que publica tu profesor; con un clic los
  trabajas en un chat con Socrates.
- **Notas**: las respuestas que guardas con **Guardar nota** en el chat.
- **Mi progreso**: cuántos chats y mensajes llevas.
- **Vincular profesor**: únete a la clase de un profesor buscándolo o con
  su código.
- **Material**: sube tus apuntes en PDF para que Socrates los use al
  responder.
- **Exámenes**: los exámenes tipo test que publican tus profesores,
  corregidos al momento.
- **Tarjetas**: cada pregunta que fallas en un examen se convierte en una
  tarjeta de repaso.
""",
        "showcase_role_guide_teacher": """
**Como profesor trabajas con Logos** (modelo de IA), un asistente para preparar
exámenes y entender en qué fallan tus alumnos.
- **Menú principal**: tu código para que los alumnos se unan a tus
  clases, estadísticas y accesos rápidos.
- **Supervisar alumnos**: lee las conversaciones de tus alumnos con
  Socrates (modelo de IA).
- **Mis clases**: los cursos y asignaturas que impartes; puedes añadir
  más.
- **Logos**: sube material de examen en PDF; chatea con Logos para
  redactar un examen o analizar las dificultades de una clase; genera un
  examen tipo test, publícalo y revisa las respuestas de cada alumno
  pregunta a pregunta.
- **Banco de preguntas**: guarda preguntas sueltas para que Logos las
  tenga en cuenta al redactar exámenes.
- **Anuncios**: publica avisos que ven los alumnos de una clase.
- **Ejercicios**: publica ejercicios que tus alumnos pueden trabajar con
  Socrates.
""",
        "showcase_role_guide_admin": """
**Como administrador gestionas toda la plataforma**, con la ayuda de
Artemis (modelo de IA).
- **Menú principal**: número de alumnos, profesores, clases y grupos.
- **Añadir usuario**: crea alumnos o profesores.
- **Profesores** y **Alumnos**: busca y filtra usuarios; consulta sus
  clases y su contraseña, cámbiala, vincula o desvincula alumnos de una
  clase, o borra cuentas.
- **Reportes de errores**: los errores que envían los usuarios.
- **🤖 Artemis** (botón de la barra lateral): pídele en lenguaje normal
  cosas como "crea un alumno de 2º ESO llamado ana_prueba" y lo hace por
  ti.
""",
        "feedback_button": "📝 Rellenar formulario",
        "feedback_caption": (
            "⭐ **Muy importante para el proyecto:** cuando hayas probado "
            "TutorAI, rellena el formulario. Tus respuestas son imprescindibles "
            "para la investigación. ¡Gracias!"
        ),
        "rate_limit_error": (
            "Ahora mismo hay mucha gente usando TutorAI. Espera un minuto y "
            "vuelve a enviar tu mensaje."
        ),
        "backup_warning": "Copia de seguridad de la base de datos: {error}",
        "backup_status_ok": "Copia de seguridad activa (Supabase).",
        "dev_login_button": "Entrar como este usuario",
        "cli_login_or_signup": "1. Iniciar sesión\n2. Crear cuenta",
        "cli_username_prompt": "Usuario: ",
        "cli_password_prompt": "Contraseña: ",
        "cli_login_failed": "Usuario o contraseña incorrectos.",
        "cli_signup_username_taken": "Ese nombre de usuario ya existe.",
        "role_label": "Tipo de cuenta",
        "role_student": "Estudiante",
        "role_teacher": "Profesor",
        "role_admin": "Administrador",
        "join_code_label": "Tu código para alumnos",
        "add_teaching_header": "Añadir asignatura que impartes",
        "add_teaching_button": "Añadir",
        "your_subjects_header": "Asignaturas que impartes",
        "your_students_header": "Tus alumnos",
        "no_students_message": "Aún no tienes alumnos vinculados.",
        "no_teaching_message": "Aún no has añadido ninguna asignatura.",
        "tests_header": "Exámenes",
        "logos_new_test_chat_header": "Crear un examen con Logos",
        "logos_mode_label": "Modo",
        "logos_mode_draft": "Crear un examen",
        "logos_mode_analyze": "Analizar dificultades de los alumnos",
        "no_student_activity_message": "No hay actividad de alumnos todavía para esta clase.",
        "analysis_opening_prompt": (
            "Analiza en qué temas están teniendo más dificultades mis alumnos "
            "y qué podría hacer al respecto."
        ),
        "draft_opening_prompt": (
            "Crea un examen completo, con preguntas y sus respuestas correctas, "
            "sobre este tema. Usa el material que he subido como referencia si "
            "está disponible."
        ),
        "screen_artemis": "Artemis",
        "artemis_intro_message": (
            "Pregúntame lo que necesites sobre la gestión de la plataforma."
        ),
        "artemis_abilities_header": "¿Qué puede hacer Artemis?",
        "action_completed_message": "Acción completada: {summary}",
        "action_failed_error": "No se pudo completar la acción: {error}",
        "save_test_header": "Guardar este examen",
        "test_title_label": "Título del examen",
        "save_test_button": "Guardar como examen",
        "test_saved_message": "Examen guardado.",
        "your_tests_header": "Tus exámenes guardados",
        "no_tests_message": "Aún no has guardado ningún examen.",
        "delete_test_button": "Eliminar examen",
        "test_deleted_message": "Examen eliminado.",
        "generate_structured_test_header": "Generar examen para tus alumnos",
        "num_questions_label": "Número de preguntas",
        "generate_test_button": "Generar examen",
        "generating_test_spinner": "Generando examen...",
        "test_generation_failed_error": "No se pudo generar ninguna pregunta válida. Inténtalo de nuevo.",
        "test_generation_partial_warning": "Se generaron {parsed} de {requested} preguntas válidas.",
        "test_preview_header": "Vista previa del examen",
        "correct_answer_label": "Respuesta correcta",
        "publish_test_button": "Publicar para los alumnos",
        "test_published_message": "Examen publicado.",
        "published_tests_header": "Exámenes publicados",
        "no_published_tests_message": "No has publicado ningún examen todavía.",
        "submissions_label": "Entregas",
        "student_answer_label": "Respuesta del alumno",
        "review_no_answers_message": "No se guardaron respuestas detalladas para esta entrega.",
        "screen_student_tests": "Exámenes",
        "available_tests_header": "Exámenes disponibles",
        "no_available_tests_message": "No tienes exámenes disponibles.",
        "start_test_button": "Empezar examen",
        "submit_answers_button": "Enviar respuestas",
        "test_completed_label": "Completado",
        "your_score_label": "Tu puntuación",
        "question_label": "Pregunta",
        "answer_missing_error": "Responde todas las preguntas antes de enviar.",
        "screen_flashcards": "Tarjetas",
        "flashcards_header": "Tus tarjetas de repaso",
        "no_flashcards_message": "No tienes tarjetas de repaso. ¡Buen trabajo!",
        "show_answer_button": "Mostrar respuesta",
        "got_it_button": "Lo tengo",
        "teacher_dashboard_header": "Tu perfil de profesor",
        "messages_count_label": "Mensajes",
        "last_active_label": "Última actividad",
        "no_activity_yet": "Sin actividad",
        "admin_dashboard_header": "Panel de administración",
        "all_users_header": "Todos los usuarios",
        "add_user_header": "Añadir usuario",
        "add_user_button": "Añadir usuario",
        "add_user_success": "Usuario creado.",
        "new_password_label": "Nueva contraseña",
        "change_password_button": "Cambiar contraseña",
        "password_changed_message": "Contraseña actualizada.",
        "delete_user_button": "Eliminar usuario",
        "confirm_delete_message": "¿Seguro que quieres eliminar a {username}? Esta acción no se puede deshacer.",
        "confirm_delete_button": "Sí, eliminar",
        "cancel_button": "Cancelar",
        "cannot_delete_self_message": "No puedes eliminar tu propia cuenta.",
        "regenerate_join_code_button": "Generar nuevo código",
        "user_deleted_message": "Usuario eliminado.",
        "teaching_list_label": "Asignaturas que imparte",
        "links_list_label": "Asignaturas vinculadas",
        "remove_link_button": "Quitar",
        "add_link_header": "Vincular a un profesor",
        "link_removed_message": "Vínculo eliminado.",
        "move_link_button": "Mover",
        "move_to_label": "Mover a",
        "confirm_move_button": "Confirmar movimiento",
        "link_moved_message": "Alumno movido a la nueva clase.",
        "admin_teachers_menu_header": "Profesores",
        "admin_students_menu_header": "Alumnos",
        "filter_by_grade_label": "Filtrar por curso",
        "filter_by_class_label": "Filtrar por clase",
        "all_grades_option": "Todos",
        "all_classes_option": "Todas",
        "homeroom_label": "Grupo",
        "password_label_admin_view": "Contraseña",
        "password_not_available_message": "No disponible (restablece la contraseña para poder verla).",
        "screen_nav_label": "Pantalla",
        "screen_main_menu": "Menú principal",
        "screen_chat": "Chat",
        "screen_supervise": "Supervisar alumnos",
        "screen_my_classes": "Mis clases",
        "screen_logos": "Logos",
        "material_for_exams_header": "Material para exámenes",
        "upload_for_exams_help": "Logos usará este material como referencia al crear o analizar exámenes.",
        "screen_link_teacher": "Vincular profesor",
        "screen_material": "Material",
        "welcome_message": "¡Bienvenido/a, {username}!",
        "stat_classes_taught": "Clases que impartes",
        "stat_students_linked": "Alumnos vinculados",
        "stat_tests_saved": "Exámenes guardados",
        "stat_total_students": "Total de alumnos",
        "stat_total_teachers": "Total de profesores",
        "stat_total_classes": "Total de clases",
        "stat_total_homerooms": "Total de grupos",
        "stat_linked_classes": "Clases vinculadas",
        "stat_chats_started": "Chats iniciados",
        "no_matching_users_message": "No se encontraron usuarios.",
        "link_teacher_header": "Vincula un profesor",
        "link_method_label": "Cómo quieres vincularte",
        "link_method_search": "Buscar profesor",
        "link_method_code": "Código de profesor",
        "search_teacher_label": "Buscar por nombre de usuario",
        "no_teachers_found": "No se encontraron profesores para esa combinación.",
        "select_teacher_label": "Elige un profesor",
        "link_button": "Vincular",
        "join_code_input_label": "Código del profesor",
        "join_code_invalid_error": "Código no válido.",
        "link_failed_error": "No se pudo vincular: ese curso no es válido para este alumno.",
        "link_success": "¡Vinculado correctamente!",
        "your_links_header": "Tus asignaturas vinculadas",
        "no_links_message": "Vincula un profesor para poder crear chats.",
        "cli_role_prompt": "1. Estudiante\n2. Profesor",
        "cli_teacher_cli_message": (
            "Los paneles de profesor y administrador solo están disponibles "
            "en la app web (streamlit run app.py)."
        ),
        "cli_join_code_prompt": "Código de un profesor (para vincularte): ",
        "cli_join_code_invalid": "Código no válido, intentalo de nuevo.",
        "cli_no_teaching_for_link": "Ese profesor no tiene asignaturas registradas.",
        "grade_label": "Curso",
        "subject_label": "Asignatura",
        "new_chat_header": "Nuevo chat",
        "create_chat_button": "Crear chat",
        "chats_header": "Tus chats",
        "no_chats_message": "Crea un chat para empezar.",
        "delete_chat_button": "Eliminar chat",
        "confirm_delete_chat_message": "¿Seguro que quieres eliminar este chat? Se borrarán todos sus mensajes y no se puede deshacer.",
        "confirm_delete_chat_button": "Sí, eliminar chat",
        "chat_deleted_message": "Chat eliminado.",
        "connection_header": "Conexión con Ollama",
        "model_label": "Elige el modelo de chat",
        "material_header": "Material de la asignatura",
        "upload_label": "Sube un PDF",
        "upload_button": "Añadir material",
        "upload_spinner": "Procesando PDF...",
        "upload_success": "Se añadieron {num_chunks} fragmentos a la base de conocimiento.",
        "chat_placeholder": "Escribe aquí tu pregunta...",
        "chat_placeholder_with_goal": "Escribe aquí tu pregunta para avanzar en tu objetivo...",
        "goal_box_set": "🎯 **Tu objetivo:** {goal}",
        "goal_box_empty": "🎯 **Tu objetivo (opcional):** escríbelo y Socrates te guiará hacia él.",
        "edit_goal_button": "✏️ Cambiar",
        "add_goal_button": "✏️ Añadir",
        "hint_button": "💡 Estoy atascado, dame una pista",
        "hint_request_message": (
            "Estoy atascado y no sé cómo seguir. Dime el dato concreto que me falta "
            "(la definición, la fórmula, la regla o el hecho), explícamelo brevemente "
            "y luego pregúntame cómo aplicarlo, pero no me des la respuesta final."
        ),
        "thinking_spinner": "Pensando...",
        "ollama_unreachable": (
            "No se pudo conectar con Groq. Comprueba tu conexión a internet "
            "y vuelve a cargar esta página."
        ),
        "ollama_not_installed": (
            "La clave de API de Groq no está configurada. "
            "Comprueba el archivo .env e inténtalo de nuevo."
        ),
        "ollama_disconnected": "Se perdió la conexión con Groq. Comprueba tu conexión a internet.",
        "cli_title": "=== TutorAI: Tutor Socrático ===",
        "cli_choose_subject": "Elige una asignatura:",
        "cli_choose_model": "Modelos disponibles:",
        "cli_choose_model_prompt": "Elige un modelo (numero): ",
        "cli_invalid_number": "Numero no válido, intentalo de nuevo.",
        "cli_instructions": "Escribe una pregunta sobre cualquier asignatura.\nEscribe 'salir' para terminar.\n",
        "cli_you_label": "Tú: ",
        "cli_tutor_label": "Tutor:",
        "cli_goodbye": "Tutor: ¡Hasta luego! Sigue cuestionando todo.",
        "cli_ollama_unreachable": (
            "No se pudo conectar con Groq. Comprueba tu conexión a internet "
            "y vuelve a intentarlo."
        ),
        "cli_ollama_not_installed": (
            "La clave de API de Groq no está configurada. "
            "Comprueba el archivo .env y vuelve a intentarlo."
        ),
        "cli_ollama_disconnected": "Tutor: No puedo conectar con Groq. Comprueba tu conexión a internet.",
        # Session timer
        "stat_session_time": "Tiempo de estudio",
        # Chat summary
        "summarize_chat_button": "Resumir este chat",
        "summarize_header": "Resumen del chat",
        "summarizing_spinner": "Generando resumen...",
        "summary_too_short_error": "Necesitas al menos 2 mensajes para generar un resumen.",
        # Progress screen
        "screen_progress": "Mi progreso",
        "stats_total_messages": "Mensajes enviados",
        "stats_messages_by_subject": "Mensajes por asignatura",
        "stats_weekly_activity": "Actividad por semana",
        "stats_no_activity": "Aún no tienes actividad registrada.",
        "stats_most_active_subject": "Asignatura más trabajada",
        # Question bank screen (teacher)
        "screen_question_bank": "Banco de preguntas",
        "save_question_header": "Añadir pregunta al banco",
        "question_text_label": "Enunciado de la pregunta",
        "answer_text_label": "Respuesta correcta",
        "save_question_button": "Guardar pregunta",
        "question_saved_message": "Pregunta guardada.",
        "your_questions_header": "Tus preguntas guardadas",
        "no_questions_message": "Aún no has guardado ninguna pregunta.",
        "delete_question_button": "Eliminar",
        "question_deleted_message": "Pregunta eliminada.",
        "question_bank_grade_filter": "Filtrar por curso",
        "question_bank_subject_filter": "Filtrar por asignatura",
        "question_bank_all_option": "Todas",
        # Notes screen
        "screen_notes": "Notas",
        "save_note_button": "Guardar nota",
        "note_saved_message": "Nota guardada.",
        "notes_header": "Tus notas guardadas",
        "no_notes_message": "Aún no has guardado ninguna nota.",
        "delete_note_button": "Eliminar",
        "note_deleted_message": "Nota eliminada.",
        "filter_notes_label": "Filtrar por asignatura",
        "all_subjects_option": "Todas",
        # Announcements (teacher)
        "screen_announcements": "Anuncios",
        "new_announcement_header": "Nuevo anuncio",
        "announcement_content_label": "Mensaje",
        "post_announcement_button": "Publicar anuncio",
        "announcement_posted_message": "Anuncio publicado.",
        "your_announcements_header": "Anuncios publicados",
        "no_announcements_teacher_message": "No has publicado ningún anuncio.",
        "delete_announcement_button": "Eliminar",
        "announcement_deleted_message": "Anuncio eliminado.",
        # Announcements (student)
        "announcements_header": "Anuncios de tus profesores",
        "no_announcements_student_message": "No tienes anuncios nuevos.",
        # Study goals
        "study_goal_header": "Tu objetivo para este chat",
        "study_goal_placeholder": "Ej: entender la derivada antes del examen",
        "save_goal_button": "Guardar",
        "goal_saved_message": "Objetivo guardado.",
        "clear_goal_button": "Borrar objetivo",
        "goal_cleared_message": "Objetivo eliminado.",
        "current_goal_label": "Objetivo",
        # Chat export
        "export_chat_button": "Exportar chat",
        # Exercises (teacher)
        "screen_exercises": "Ejercicios",
        "new_exercise_header": "Nuevo ejercicio",
        "exercise_title_label": "Título del ejercicio",
        "exercise_content_label": "Enunciado",
        "publish_exercise_button": "Publicar ejercicio",
        "exercise_published_message": "Ejercicio publicado.",
        "your_exercises_header": "Ejercicios publicados",
        "no_exercises_teacher_message": "No has publicado ningún ejercicio.",
        "delete_exercise_button": "Eliminar",
        "exercise_deleted_message": "Ejercicio eliminado.",
        # Exercises (student)
        "available_exercises_header": "Ejercicios de tus profesores",
        "no_exercises_student_message": "No tienes ejercicios disponibles.",
        "work_exercise_button": "Trabajar con Socrates",
        "exercises_hint": "Tienes {n} ejercicio(s) pendiente(s). Ve a la pantalla Ejercicios.",
        # Bug reports
        "report_bug_header": "🐛 Reportar un error",
        "report_bug_label": "Describe el error",
        "report_bug_button": "Enviar reporte",
        "report_bug_success": "¡Reporte enviado! Gracias.",
        "report_bug_empty_error": "Por favor describe el error antes de enviarlo.",
        # Admin bug list
        "screen_bug_reports": "Reportes de errores",
        "bug_reports_header": "Reportes de errores enviados",
        "no_bug_reports_message": "No hay reportes de errores.",
        "bug_report_from": "De",
    },
    "en": {
        "app_title": "TutorAI: your Socratic tutor",
        "language_label": "Language",
        "login_tab": "Log in",
        "signup_tab": "Sign up",
        "username_label": "Username",
        "password_label": "Password",
        "login_button": "Log in",
        "signup_button": "Sign up",
        "logout_button": "Log out",
        "logged_in_as": "Logged in as",
        "login_failed_error": "Incorrect username or password.",
        "signup_username_taken_error": "That username is already taken.",
        "signup_missing_fields_error": "Enter a username and a password.",
        "dev_login_warning": (
            "Test mode: log in as any user without a password. This is "
            "temporary and must be removed before using the app for real."
        ),
        "dev_login_label": "User (test mode)",
        "public_test_intro": (
            "Welcome to the TutorAI test version. Create your student "
            "account (username and password, then your grade), then start "
            "talking to Socrates, your Socratic tutor. Your account and "
            "chats are saved, so you can come back any time."
        ),
        "how_it_works_header": "ℹ️ How does TutorAI work?",
        "how_it_works_cta": "👉 First time here? Read how TutorAI works before you start (1 minute)",
        "new_chat_button": "➕ New chat",
        "first_chat_prompt": (
            "👇 **Start here:** press **➕ New chat** to create your first chat "
            "with Socrates. You'll choose the subject next."
        ),
        "choose_subject_prompt": "**Which subject do you want to talk about?**",
        "go_to_chat_button": "💬 Go to the chat with Socrates",
        "how_it_works_body": """
**Socrates is a Socratic tutor.** It doesn't hand you the answer: it
helps you get there yourself with questions, like a good teacher would.

**Getting started**
1. **Create your account** in two steps: first your username and
   password, then your grade. All the subjects of your grade will be
   available.
2. Go to **Chat** (or press **💬 Go to the chat with Socrates** on the
   *Main menu*), press **➕ New chat** and pick the subject.
3. **Optional:** in the box at the bottom, press **✏️ Add** and write
   your goal (for example, "understand fractions before the exam").
   Socrates will keep it in mind and guide you towards it.
4. Type your question or the exercise in **"Type your question
   here..."** and answer its questions. The more you explain your
   thinking, the better it can guide you.
5. Stuck? Press **💡 I'm stuck, give me a hint**. It will give you a
   fact, a formula or one concrete step, but never the final answer:
   the last step is yours.

You can open several chats, one per question or subject, and switch
between them in the **Your chats** list. If something breaks, tell us
with **🐛 Report a bug**, in the sidebar (on a phone, open it with the
button at the top left).

**Your data**
Your account and chats are saved, so you can come back another day.
This is a test version: the organizer can read chats to improve the
app, so don't write personal information. You can delete your account
and data any time from the *Main menu*.

**When you're done, fill in the form** with the
**📝 Fill in the form** button: it's essential for the project. Thank you!
""",
        "signup_username_hint": "Use a nickname, not your real name.",
        "signup_password_hint": "Use a new password you don't use on other websites.",
        "privacy_notice_header": "🔒 Privacy information (read it before signing up)",
        "privacy_notice_body": """
**Who is responsible?** The student carrying out this school research
project in Madrid. Contact: {contact}.

**What is your data used for?** Only for the school research project:
testing how an AI tutor works and improving it. It is never sold or used
for advertising. The project's results will only be published in an
anonymous, aggregated form that can't identify you.

**What data is collected?** Your username, grade, the subjects you
choose, your conversations with Socrates and any bugs you report. Your
password is stored with one-way encryption: nobody can see it, not even
the organizer. Don't write personal information (real name, address,
phone number, school…) in the chats.

**Who can see your conversations?** The project organizer, to analyse
them. To generate replies, your messages are sent to Groq (a US
company). The website is hosted on Streamlit Community Cloud (US) and
the database backup is stored on Supabase.

**Legal basis:** your consent (GDPR art. 6.1.a). You can withdraw it any
time by deleting your account from the *Main menu*.

**Under 14s:** need consent from a parent or legal guardian (Spanish
LOPDGDD art. 7).

**How long is it kept?** Only while the project lasts: all data is
deleted automatically on **{end_date}** at the latest. If you delete
your account before then, it's gone immediately, and from backups within
24 hours.

**Your rights:** you can ask to access, correct or delete your data by
writing to {contact}, or delete it yourself from the *Main menu*. If you
think it hasn't been handled properly, you can complain to the Spanish
Data Protection Agency (www.aepd.es).

**Artificial intelligence:** Socrates is an AI and can make mistakes.
It's a study tool, not a replacement for your teacher.
""",
        "privacy_contact_fallback": "the project organizer, through the form",
        "consent_research_checkbox": (
            "I agree that my data (username, grade, subjects and conversations) "
            "is collected and used only for this school research project, as "
            "explained in the privacy information."
        ),
        "consent_age_checkbox": (
            "I am 14 or older, or my parent or legal guardian has agreed to me "
            "using this app."
        ),
        "consent_required_error": "To create your account you need to tick both boxes.",
        "password_hidden_public_test": (
            "On the test site passwords are only stored with one-way "
            "encryption. You can set a new one if needed."
        ),
        "delete_account_header": "🗑️ Delete my account and data",
        "delete_account_body": (
            "Your account and all your conversations will be deleted immediately, "
            "and from backups within 24 hours. This can't be undone."
        ),
        "delete_account_button": "Delete my account",
        "delete_account_confirm_button": "Yes, delete permanently",
        "ai_disclaimer": (
            "You're talking to an artificial intelligence: it can make mistakes. "
            "Check anything important with your teacher."
        ),
        "signup_step1_caption": "Step 1 of 2: choose your username and password.",
        "signup_continue_button": "Continue →",
        "signup_step2_header": "Step 2 of 2: your grade",
        "signup_step2_caption": (
            "Hi, **{username}**. Choose your grade: all of its subjects will be "
            "available, and Socrates will match its explanations to your level."
        ),
        "signup_back_button": "← Back",
        "showcase_guide_cta": "👉 Start here: guide to the TutorAI demo (2 minutes)",
        "showcase_guide_body": """
**What is TutorAI?** An artificial-intelligence tutor for students from
1º ESO to 2º Bachillerato that follows the **Socratic method**: instead
of giving the answer, it guides the student with questions and, when
they're stuck, with hints (a fact, a formula, a step), but never the
final solution.

There are three account types, each with its own AI assistant:
- 🎓 **Student → Socrates** (AI model), the Socratic tutor.
- 🧑‍🏫 **Teacher → Logos** (AI model), which helps prepare tests and see where
  students struggle.
- 🛡️ **Admin → Artemis** (AI model), which manages the platform and makes changes
  when you ask it to.

**How to log in:** choose a user in any of the three lists below and
press **Log in**. No password needed (every sample account uses 1234).
To switch user, press **↩** in the sidebar. Once in, you'll see a guide
to what that type of user can do.

**Sample data:** 120 students, 10 teachers and an admin. Every student
already has several conversations with Socrates, and every teacher two
example tests that most of their students have already taken (with
their marks and flashcards). This version is independent: you can
create, change or delete anything without affecting any other.

**Suggested tour (10 minutes)**
1. Log in as a **student**, go to **Chat**, press **➕ New chat** and ask
   something, e.g. "I don't understand how to solve 2x + 3 = 11". Try
   **💡 I'm stuck, give me a hint** and the **🎯 goal**.
2. Log in as a **teacher**: **Supervise students** shows their students'
   chats. In **Logos**, generate a multiple-choice test and publish it,
   or ask for an analysis of a class's difficulties.
3. Log back in as one of their students: the test appears under
   **Tests**, and every question they get wrong becomes one of their
   **Flashcards**.
4. Log in as the **admin**, manage users and classes, and ask
   **🤖 Artemis** something like "create a 2º ESO student called
   ana_prueba".
""",
        "showcase_login_header": "🔑 Log in as a sample user",
        "showcase_login_caption": (
            "Choose a user in any of the three lists and press **Log in**. "
            "No password needed."
        ),
        "showcase_students_label": "🎓 Students",
        "showcase_teachers_label": "🧑‍🏫 Teachers",
        "showcase_admins_label": "🛡️ Admin",
        "showcase_enter_button": "Log in",
        "ai_model_suffix": "(AI model)",
        "showcase_password_login_header": "Or log in with username and password, or create a new account",
        "showcase_role_guide_cta": "ℹ️ Guide: what you can do with this account",
        "showcase_role_guide_student": """
**As a student you talk to Socrates** (AI model), a tutor that guides you with
questions instead of giving you the answer.
- **Main menu**: your grade, homeroom, classes and your teachers'
  announcements.
- **Chat**: press **➕ New chat**, pick the subject and ask. You can set a
  **🎯 goal** and press **💡 I'm stuck, give me a hint** when stuck.
- **Exercises**: exercises your teacher publishes; one click takes them
  into a chat with Socrates.
- **Notes**: replies you save with **Save note** in the chat.
- **My progress**: how many chats and messages you have.
- **Link teacher**: join a teacher's class by searching for them or with
  their code.
- **Material**: upload your notes as PDFs so Socrates uses them in its
  answers.
- **Tests**: multiple-choice tests your teachers publish, marked
  instantly.
- **Flashcards**: every test question you get wrong becomes a flashcard
  to review.
""",
        "showcase_role_guide_teacher": """
**As a teacher you work with Logos** (AI model), an assistant for preparing tests
and understanding where your students struggle.
- **Main menu**: your code for students to join your classes,
  statistics and shortcuts.
- **Supervise students**: read your students' conversations with
  Socrates (AI model).
- **My classes**: the grades and subjects you teach; you can add more.
- **Logos**: upload exam material as PDFs; chat with Logos to draft a
  test or analyse a class's difficulties; generate a multiple-choice
  test, publish it and review each student's answers question by
  question.
- **Question bank**: save individual questions for Logos to take into
  account when drafting tests.
- **Announcements**: post notices for a class's students.
- **Exercises**: publish exercises your students can work on with
  Socrates.
""",
        "showcase_role_guide_admin": """
**As the admin you manage the whole platform**, with the help of
Artemis (AI model).
- **Main menu**: number of students, teachers, classes and homerooms.
- **Add user**: create students or teachers.
- **Teachers** and **Students**: search and filter users; see their
  classes and password, change it, link or unlink students from a class,
  or delete accounts.
- **Bug reports**: bugs users send in.
- **🤖 Artemis** (sidebar button): ask it in plain language for things
  like "create a 2º ESO student called ana_prueba" and it does it for
  you.
""",
        "feedback_button": "📝 Fill in the form",
        "feedback_caption": (
            "⭐ **Very important for the project:** once you've tried "
            "TutorAI, please fill in the form. Your answers are essential "
            "for the research. Thank you!"
        ),
        "rate_limit_error": (
            "Lots of people are using TutorAI right now. Wait a minute and "
            "send your message again."
        ),
        "backup_warning": "Database backup: {error}",
        "backup_status_ok": "Database backup active (Supabase).",
        "dev_login_button": "Log in as this user",
        "cli_login_or_signup": "1. Log in\n2. Sign up",
        "cli_username_prompt": "Username: ",
        "cli_password_prompt": "Password: ",
        "cli_login_failed": "Incorrect username or password.",
        "cli_signup_username_taken": "That username is already taken.",
        "role_label": "Account type",
        "role_student": "Student",
        "role_teacher": "Teacher",
        "role_admin": "Admin",
        "join_code_label": "Your code for students",
        "add_teaching_header": "Add a subject you teach",
        "add_teaching_button": "Add",
        "your_subjects_header": "Subjects you teach",
        "your_students_header": "Your students",
        "no_students_message": "You don't have any linked students yet.",
        "no_teaching_message": "You haven't added any subjects yet.",
        "tests_header": "Tests",
        "logos_new_test_chat_header": "Create a test with Logos",
        "logos_mode_label": "Mode",
        "logos_mode_draft": "Draft a test",
        "logos_mode_analyze": "Analyze student struggles",
        "no_student_activity_message": "No student activity yet for this class.",
        "analysis_opening_prompt": (
            "Analyze where my students are struggling the most and suggest "
            "what I could do about it."
        ),
        "draft_opening_prompt": (
            "Create a complete test, with questions and their correct "
            "answers, on this topic. Use the material I've uploaded as a "
            "reference if available."
        ),
        "screen_artemis": "Artemis",
        "artemis_intro_message": "Ask me anything about managing the platform.",
        "artemis_abilities_header": "What can Artemis do?",
        "action_completed_message": "Action completed: {summary}",
        "action_failed_error": "Could not complete the action: {error}",
        "save_test_header": "Save this test",
        "test_title_label": "Test title",
        "save_test_button": "Save as test",
        "test_saved_message": "Test saved.",
        "your_tests_header": "Your saved tests",
        "no_tests_message": "You haven't saved any tests yet.",
        "delete_test_button": "Delete test",
        "test_deleted_message": "Test deleted.",
        "generate_structured_test_header": "Generate a test for your students",
        "num_questions_label": "Number of questions",
        "generate_test_button": "Generate test",
        "generating_test_spinner": "Generating test...",
        "test_generation_failed_error": "Could not generate any valid questions. Try again.",
        "test_generation_partial_warning": "Generated {parsed} of {requested} valid questions.",
        "test_preview_header": "Test preview",
        "correct_answer_label": "Correct answer",
        "publish_test_button": "Publish to students",
        "test_published_message": "Test published.",
        "published_tests_header": "Published tests",
        "no_published_tests_message": "You haven't published any tests yet.",
        "submissions_label": "Submissions",
        "student_answer_label": "Student's answer",
        "review_no_answers_message": "No detailed answers were saved for this submission.",
        "screen_student_tests": "Tests",
        "available_tests_header": "Available tests",
        "no_available_tests_message": "You have no tests available.",
        "start_test_button": "Start test",
        "submit_answers_button": "Submit answers",
        "test_completed_label": "Completed",
        "your_score_label": "Your score",
        "question_label": "Question",
        "answer_missing_error": "Answer all questions before submitting.",
        "screen_flashcards": "Flashcards",
        "flashcards_header": "Your flashcards",
        "no_flashcards_message": "You have no flashcards. Nice work!",
        "show_answer_button": "Show answer",
        "got_it_button": "Got it",
        "teacher_dashboard_header": "Your teacher profile",
        "messages_count_label": "Messages",
        "last_active_label": "Last active",
        "no_activity_yet": "No activity yet",
        "admin_dashboard_header": "Admin dashboard",
        "all_users_header": "All users",
        "add_user_header": "Add user",
        "add_user_button": "Add user",
        "add_user_success": "User created.",
        "new_password_label": "New password",
        "change_password_button": "Change password",
        "password_changed_message": "Password updated.",
        "delete_user_button": "Delete user",
        "confirm_delete_message": "Are you sure you want to delete {username}? This cannot be undone.",
        "confirm_delete_button": "Yes, delete",
        "cancel_button": "Cancel",
        "cannot_delete_self_message": "You can't delete your own account.",
        "regenerate_join_code_button": "Regenerate code",
        "user_deleted_message": "User deleted.",
        "teaching_list_label": "Subjects taught",
        "links_list_label": "Linked subjects",
        "remove_link_button": "Remove",
        "add_link_header": "Link to a teacher",
        "link_removed_message": "Link removed.",
        "move_link_button": "Move",
        "move_to_label": "Move to",
        "confirm_move_button": "Confirm move",
        "link_moved_message": "Student moved to the new class.",
        "admin_teachers_menu_header": "Teachers",
        "admin_students_menu_header": "Students",
        "filter_by_grade_label": "Filter by grade",
        "filter_by_class_label": "Filter by class",
        "all_grades_option": "All",
        "all_classes_option": "All",
        "homeroom_label": "Homeroom",
        "password_label_admin_view": "Password",
        "password_not_available_message": "Not available (reset the password to be able to view it).",
        "screen_nav_label": "Screen",
        "screen_main_menu": "Main menu",
        "screen_chat": "Chat",
        "screen_supervise": "Supervise students",
        "screen_my_classes": "My classes",
        "screen_logos": "Logos",
        "material_for_exams_header": "Material for exams",
        "upload_for_exams_help": "Logos will use this material as reference when drafting or analyzing exams.",
        "screen_link_teacher": "Link teacher",
        "screen_material": "Material",
        "welcome_message": "Welcome, {username}!",
        "stat_classes_taught": "Classes you teach",
        "stat_students_linked": "Linked students",
        "stat_tests_saved": "Saved tests",
        "stat_total_students": "Total students",
        "stat_total_teachers": "Total teachers",
        "stat_total_classes": "Total classes",
        "stat_total_homerooms": "Total homerooms",
        "stat_linked_classes": "Linked classes",
        "stat_chats_started": "Chats started",
        "no_matching_users_message": "No matching users.",
        "link_teacher_header": "Link a teacher",
        "link_method_label": "How do you want to link",
        "link_method_search": "Search for a teacher",
        "link_method_code": "Teacher code",
        "search_teacher_label": "Search by username",
        "no_teachers_found": "No teachers found for that combination.",
        "select_teacher_label": "Choose a teacher",
        "link_button": "Link",
        "join_code_input_label": "Teacher's code",
        "join_code_invalid_error": "Invalid code.",
        "link_failed_error": "Could not link: that grade isn't valid for this student.",
        "link_success": "Linked successfully!",
        "your_links_header": "Your linked subjects",
        "no_links_message": "Link a teacher to be able to create chats.",
        "cli_role_prompt": "1. Student\n2. Teacher",
        "cli_teacher_cli_message": (
            "Teacher and admin dashboards are only available in the web "
            "app (streamlit run app.py)."
        ),
        "cli_join_code_prompt": "A teacher's code (to link to them): ",
        "cli_join_code_invalid": "Invalid code, try again.",
        "cli_no_teaching_for_link": "That teacher has no subjects registered yet.",
        "grade_label": "Grade",
        "subject_label": "Subject",
        "new_chat_header": "New chat",
        "create_chat_button": "Create chat",
        "chats_header": "Your chats",
        "no_chats_message": "Create a chat to get started.",
        "delete_chat_button": "Delete chat",
        "confirm_delete_chat_message": "Are you sure you want to delete this chat? All of its messages will be erased and this cannot be undone.",
        "confirm_delete_chat_button": "Yes, delete chat",
        "chat_deleted_message": "Chat deleted.",
        "connection_header": "Ollama connection",
        "model_label": "Choose the chat model",
        "material_header": "Course material",
        "upload_label": "Upload a PDF",
        "upload_button": "Add material",
        "upload_spinner": "Processing PDF...",
        "upload_success": "Added {num_chunks} chunks to the knowledge base.",
        "chat_placeholder": "Type your question here...",
        "chat_placeholder_with_goal": "Type your question here to work towards your goal...",
        "goal_box_set": "🎯 **Your goal:** {goal}",
        "goal_box_empty": "🎯 **Your goal (optional):** write it down and Socrates will guide you towards it.",
        "edit_goal_button": "✏️ Change",
        "add_goal_button": "✏️ Add",
        "hint_button": "💡 I'm stuck, give me a hint",
        "hint_request_message": (
            "I'm stuck and I don't know how to carry on. Tell me the specific piece "
            "I'm missing (the definition, the formula, the rule or the fact), explain "
            "it briefly, then ask me how to apply it -- but don't give me the final answer."
        ),
        "thinking_spinner": "Thinking...",
        "ollama_unreachable": "Could not connect to Groq. Check your internet connection and reload this page.",
        "ollama_not_installed": (
            "Groq API key is not configured. "
            "Check your .env file and try again."
        ),
        "ollama_disconnected": "Lost connection to Groq. Check your internet connection.",
        "cli_title": "=== TutorAI: Socratic Tutor ===",
        "cli_choose_subject": "Choose a subject:",
        "cli_choose_model": "Available models:",
        "cli_choose_model_prompt": "Choose a model (number): ",
        "cli_invalid_number": "Invalid number, try again.",
        "cli_instructions": "Type a question about any subject.\nType 'quit' to exit.\n",
        "cli_you_label": "You: ",
        "cli_tutor_label": "Tutor:",
        "cli_goodbye": "Tutor: Goodbye! Keep questioning everything.",
        "cli_ollama_unreachable": "Could not connect to Groq. Check your internet connection and try again.",
        "cli_ollama_not_installed": (
            "Groq API key is not configured. "
            "Check your .env file and try again."
        ),
        "cli_ollama_disconnected": "Tutor: I can't reach Groq. Check your internet connection.",
        # Session timer
        "stat_session_time": "Study time",
        # Chat summary
        "summarize_chat_button": "Summarise this chat",
        "summarize_header": "Chat summary",
        "summarizing_spinner": "Generating summary...",
        "summary_too_short_error": "You need at least 2 messages to generate a summary.",
        # Progress screen
        "screen_progress": "My progress",
        "stats_total_messages": "Messages sent",
        "stats_messages_by_subject": "Messages by subject",
        "stats_weekly_activity": "Activity by week",
        "stats_no_activity": "No activity recorded yet.",
        "stats_most_active_subject": "Most studied subject",
        # Question bank screen (teacher)
        "screen_question_bank": "Question bank",
        "save_question_header": "Add a question to the bank",
        "question_text_label": "Question text",
        "answer_text_label": "Correct answer",
        "save_question_button": "Save question",
        "question_saved_message": "Question saved.",
        "your_questions_header": "Your saved questions",
        "no_questions_message": "You haven't saved any questions yet.",
        "delete_question_button": "Delete",
        "question_deleted_message": "Question deleted.",
        "question_bank_grade_filter": "Filter by grade",
        "question_bank_subject_filter": "Filter by subject",
        "question_bank_all_option": "All",
        # Notes screen
        "screen_notes": "Notes",
        "save_note_button": "Save note",
        "note_saved_message": "Note saved.",
        "notes_header": "Your saved notes",
        "no_notes_message": "You haven't saved any notes yet.",
        "delete_note_button": "Delete",
        "note_deleted_message": "Note deleted.",
        "filter_notes_label": "Filter by subject",
        "all_subjects_option": "All",
        # Announcements (teacher)
        "screen_announcements": "Announcements",
        "new_announcement_header": "New announcement",
        "announcement_content_label": "Message",
        "post_announcement_button": "Post announcement",
        "announcement_posted_message": "Announcement posted.",
        "your_announcements_header": "Posted announcements",
        "no_announcements_teacher_message": "You haven't posted any announcements.",
        "delete_announcement_button": "Delete",
        "announcement_deleted_message": "Announcement deleted.",
        # Announcements (student)
        "announcements_header": "Announcements from your teachers",
        "no_announcements_student_message": "No new announcements.",
        # Study goals
        "study_goal_header": "Your goal for this chat",
        "study_goal_placeholder": "E.g. understand derivatives before the exam",
        "save_goal_button": "Save",
        "goal_saved_message": "Goal saved.",
        "clear_goal_button": "Clear goal",
        "goal_cleared_message": "Goal cleared.",
        "current_goal_label": "Goal",
        # Chat export
        "export_chat_button": "Export chat",
        # Exercises (teacher)
        "screen_exercises": "Exercises",
        "new_exercise_header": "New exercise",
        "exercise_title_label": "Exercise title",
        "exercise_content_label": "Problem statement",
        "publish_exercise_button": "Publish exercise",
        "exercise_published_message": "Exercise published.",
        "your_exercises_header": "Published exercises",
        "no_exercises_teacher_message": "You haven't published any exercises.",
        "delete_exercise_button": "Delete",
        "exercise_deleted_message": "Exercise deleted.",
        # Exercises (student)
        "available_exercises_header": "Exercises from your teachers",
        "no_exercises_student_message": "No exercises available.",
        "work_exercise_button": "Work with Socrates",
        "exercises_hint": "You have {n} pending exercise(s). Go to the Exercises screen.",
        # Bug reports
        "report_bug_header": "🐛 Report a bug",
        "report_bug_label": "Describe the bug",
        "report_bug_button": "Send report",
        "report_bug_success": "Report sent! Thank you.",
        "report_bug_empty_error": "Please describe the bug before submitting.",
        # Admin bug list
        "screen_bug_reports": "Bug reports",
        "bug_reports_header": "Submitted bug reports",
        "no_bug_reports_message": "No bug reports yet.",
        "bug_report_from": "From",
    },
}
