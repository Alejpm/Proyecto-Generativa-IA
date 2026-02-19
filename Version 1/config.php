<?php
$conexion = new mysqli("localhost", "root", "", "banner_ai");

if ($conexion->connect_error) {
    die("Error de conexión: " . $conexion->connect_error);
}
?>

