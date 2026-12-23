-- ==========================================
-- EJECUTAR EL ARCHIVO SQL ENTERO DE UNA VEZ
-- YA CUENTA CON TODO LO NECESARIO PARA LA BD
-- ==========================================

DROP DATABASE IF EXISTS instituto;

CREATE DATABASE IF NOT EXISTS instituto
DEFAULT CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE instituto;

-- ==========================================
-- TABLA: alumnos
-- ==========================================

CREATE TABLE alumnos (
    ID INT NOT NULL AUTO_INCREMENT,
    Nombre VARCHAR(10) DEFAULT NULL,
    Apellidos VARCHAR(40) DEFAULT NULL,
    Correo VARCHAR(50) DEFAULT NULL,
    Curso INT DEFAULT NULL,
    PRIMARY KEY (ID)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO alumnos (ID, Nombre, Apellidos, Correo, Curso) VALUES
(1, 'Jesús', 'Izquierdo', 'jizquierdocuadrado@educa.madrid.org', 2),
(2, 'Samuel', 'Alonso', 'samuel.alonso22@educa.madrid.org', 2),
(3, 'Jonanghel', 'Barrera', 'jbarrerarodriguez@educa.madrid.org', 2),
(4, 'Nabl', 'Ben', 'alejandro.ben@educa.madrid.org', 2),
(5, 'Sergio', 'Clonaru', 'sergio.clonaru@educa.madrid.org', 2),
(6, 'Jherson', 'Diaz', 'jherson.diaz@educa.madrid.org', 2),
(7, 'Helena', 'Delafuente', 'helena.delafuente@educa.madrid.org', 2),
(8, 'Rocío', 'Gutierrez', 'rocio.gutierrez@educa.madrid.org', 2),
(9, 'Angel', 'Hernandez', 'angel.hernandez39@educa.madrid.org', 2),
(10, 'Miguel', 'Millon', 'miguel.millon@educa.madrid.org', 2),
(11, 'Ioana', 'Opris', 'ico040@educa.madrid.org', 2),
(12, 'Carmelo', 'Puertas', 'carmelo.puertas@educa.madrid.org', 2),
(13, 'Daniel', 'Rodriguez', 'daniel.rodriguez@educa.madrid.org', 2),
(14, 'Clara', 'Ventosa', 'clara.ventosa@educa.madrid.org', 2);


-- ==========================================
-- TABLA: cursos
-- ==========================================

CREATE TABLE cursos (
    ID INT NOT NULL AUTO_INCREMENT,
    Ciclo VARCHAR(4) DEFAULT NULL,
    numCurso VARCHAR(2) DEFAULT NULL,
    PRIMARY KEY (ID)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO cursos (ID, Ciclo, numCurso) VALUES
(1, 'DAM', '1º'),
(2, 'DAM', '2º'),
(3, 'DAW', '1º'),
(4, 'DAW', '2º'),
(5, 'ASIR', '1º'),
(6, 'ASIR', '2º');


-- ==========================================
-- TABLA: modulos
-- ==========================================

CREATE TABLE modulos (
    ID INT NOT NULL,
    Nombre VARCHAR(80) DEFAULT NULL,
    Corto VARCHAR(4) DEFAULT NULL,
    id_curso INT DEFAULT NULL,
    PRIMARY KEY (ID),
    KEY fk_modulos_cursos (id_curso),
    CONSTRAINT fk_modulos_cursos
        FOREIGN KEY (id_curso)
        REFERENCES cursos (ID)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO modulos (ID, Nombre, Corto, id_curso) VALUES
(179, 'Inglés Profesional GS', 'ING', 2),
(316, 'Programación en Python', 'PeP', 2),
(486, 'Acceso a Datos', 'A.D', 2),
(488, 'Desarrollo de Interfaces', 'D.I', 2),
(489, 'Programación Multimedia y Disp. Móviles', 'PMDM', 2),
(490, 'Programación de Servicios y Procesos', 'PSP', 2),
(491, 'Sistemas de Gestión Empresarial', 'SGE', 2),
(1665, 'Digitalización', 'DIG', 2),
(1708, 'Sostenibilidad', 'SOST', 2),
(1710, 'Itinerario para la Empleabilidad II', 'IPE2', 2),
(2000, 'Bases de datos', 'BD', 1),
(2001, 'Entornos de desarrollo', 'ED', 1),
(2002, 'Lenguajes de marcas y sistemas de gestion de informacion', 'LMSG', 1),
(2003, 'Programacion', 'PROG', 1),
(2004, 'Sistemas informaticos', 'SI', 1),
(2005, 'Itinerario para la Empleabilidad I', 'IPE1', 1),
(2006, 'Bases de datos', 'BD', 3),
(2007, 'Entornos de desarrollo', 'ED', 3),
(2008, 'Lenguajes de marcas y sistemas de gestion de informacion', 'LMSG', 3),
(2009, 'Programacion', 'PROG', 3),
(2010, 'Sistemas informaticos', 'SI', 3),
(2011, 'Itinerario para la Empleabilidad I', 'IPE1', 3),
(2012, 'Desarrollo web en entorno cliente', 'DWEC', 4),
(2013, 'Desarrollo web en entorno servidor', 'DWES', 4),
(2014, 'Despliegue de aplicaciones web', 'DAW', 4),
(2015, 'Diseno de interfaces web', 'DIW', 4),
(2016, 'Ingles profesional GS', 'ING', 4),
(2017, 'Itinerario para la Empleabilidad II', 'IPE2', 4),
(2018, 'Digitalizacion', 'DIG', 4),
(2019, 'Sostenibilidad', 'SOST', 4),
(2020, 'Proyecto intermodular de desarrollo web', 'PI', 4),
(2021, 'Fundamentos de hardware', 'FH', 5),
(2022, 'Gestion de bases de datos', 'GBD', 5),
(2023, 'Implantacion de sistemas operativos', 'ISO', 5),
(2024, 'Lenguajes de marcas y sistemas de gestion de informacion', 'LMSG', 5),
(2025, 'Planificacion y administracion de redes', 'PAR', 5),
(2026, 'Itinerario para la Empleabilidad I', 'IPE1', 5),
(2027, 'Administracion de sistemas operativos', 'ASO', 6),
(2028, 'Servicios de red e Internet', 'SRI', 6),
(2029, 'Implantacion de aplicaciones web', 'IAW', 6),
(2030, 'Administracion de sistemas gestores de bases de datos', 'ASGB', 6),
(2031, 'Seguridad y alta disponibilidad', 'SAD', 6),
(2032, 'Ingles profesional GS', 'ING', 6),
(2033, 'Itinerario para la Empleabilidad II', 'IPE2', 6),
(2034, 'Digitalizacion', 'DIG', 6),
(2035, 'Sostenibilidad', 'SOST', 6),
(2036, 'Proyecto intermodular de administracion de sistemas', 'PI', 6),
(2037, 'Fundamentos de computacion en la nube', 'FCC', 1),
(2039, 'Fundamentos de computacion en la nube', 'FCC', 3),
(2040, 'Programacion en Python', 'PeP', 4),
(2041, 'Fundamentos de programacion', 'FPRO', 5),
(2042, 'Arquitecturas en la nube', 'ANC', 6);


-- ==========================================
-- TABLA: notas
-- ==========================================

CREATE TABLE notas (
    ID_Alumno INT NOT NULL,
    ID_Modulo INT NOT NULL,
    Nota DECIMAL(5,2) DEFAULT NULL,
    id_curso INT DEFAULT NULL,
    PRIMARY KEY (ID_Alumno, ID_Modulo)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO notas (ID_Alumno, ID_Modulo, Nota, id_curso) SELECT alumnos.ID, modulos.ID, 0.00, 2 FROM alumnos CROSS JOIN modulos WHERE alumnos.ID BETWEEN 1 AND 14 AND modulos.ID IN (179, 316, 486, 488, 489, 490, 491, 1665, 1708, 1710);