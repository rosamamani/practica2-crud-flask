-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 30-11-2026 a las 15:48:26
-- Versión del servidor: 10.4.32-MariaDB
-- Versión de PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `academico`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `carreras`
--

CREATE TABLE `carreras` (
  `id` int(11) NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `descripcion` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `carreras`
--

INSERT INTO `carreras` (`id`, `nombre`, `descripcion`) VALUES
(1, 'Informática', 'Desarrollo de software, redes e inteligencia artificial.'),
(2, 'Matemática', 'Análisis matemático, estadística y modelado.'),
(3, 'Física', 'Estudio de la materia, energía y fenómenos naturales.');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `estudiantes`
--

CREATE TABLE `estudiantes` (
  `id` int(11) NOT NULL,
  `nombre` varchar(80) NOT NULL,
  `apellido` varchar(80) NOT NULL,
  `correo` varchar(120) NOT NULL,
  `carrera_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `estudiantes`
--

INSERT INTO `estudiantes` (`id`, `nombre`, `apellido`, `correo`, `carrera_id`) VALUES
(1, 'Magaly Rosa', 'Mamani Mamani', 'magaly.mamani@umsa.bo', 1),
(2, 'Carlos', 'Quispe Condori', 'carlos.quispe@umsa.bo', 1),
(3, 'Lucía', 'Fernández Ríos', 'lucia.fernandez@umsa.bo', 1),
(4, 'Diego', 'Choque Vargas', 'diego.choque@umsa.bo', 1),
(5, 'Ana', 'Pérez Mendoza', 'ana.perez@umsa.bo', 1),
(6, 'Luis', 'Gutiérrez Ticona', 'luis.gutierrez@umsa.bo', 1),
(7, 'Sofía', 'Apaza Cruz', 'sofia.apaza@umsa.bo', 2),
(8, 'Mateo', 'Huanca Flores', 'mateo.huanca@umsa.bo', 2),
(9, 'Valeria', 'Laura Bautista', 'valeria.laura@umsa.bo', 2),
(10, 'Jorge', 'Condori Nina', 'jorge.condori@umsa.bo', 2),
(11, 'Camila', 'Poma Salazar', 'camila.poma@umsa.bo', 2),
(12, 'Andrés', 'Callisaya Copa', 'andres.callisaya@umsa.bo', 3),
(13, 'Elena', 'Ticona Ramos', 'elena.ticona@umsa.bo', 3),
(14, 'Fernando', 'Vargas Aliaga', 'fernando.vargas@umsa.bo', 3),
(15, 'Paola', 'Mendoza Silva', 'paola.mendoza@umsa.bo', 3);

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `carreras`
--
ALTER TABLE `carreras`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `nombre` (`nombre`);

--
-- Indices de la tabla `estudiantes`
--
ALTER TABLE `estudiantes`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `correo` (`correo`),
  ADD KEY `fk_estudiantes_carreras` (`carrera_id`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `carreras`
--
ALTER TABLE `carreras`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT de la tabla `estudiantes`
--
ALTER TABLE `estudiantes`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=16;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `estudiantes`
--
ALTER TABLE `estudiantes`
  ADD CONSTRAINT `fk_estudiantes_carreras` FOREIGN KEY (`carrera_id`) REFERENCES `carreras` (`id`) ON UPDATE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
