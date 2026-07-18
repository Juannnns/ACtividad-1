def clasificar_velocidad(v):
	if v < 10:
		return "Velocidad Baja"
	elif v < 25:
		return "Velocidad Media"
	else:
		return "Velocidad Alta"


def simulate_acceleration(masa, fuerza, vmax=40.0):
	a = fuerza / masa
	print(f"\nAceleración obtenida: {a:.4f} m/s^2\n")
	t = 0
	print(f"{'Tiempo(s)':>10} {'Velocidad(m/s)':>15} {'Distancia(m)':>15} {'Estado':>15}")
	while True:
		v = a * t
		s = 0.5 * a * t**2
		if v <= vmax:
			estado = clasificar_velocidad(v)
			print(f"{t:10d} {v:15.4f} {s:15.4f} {estado:>15}")
		if v >= vmax:
			break
		t += 1

	t_exact = vmax / a
	s_exact = 0.5 * a * t_exact**2
	print("\nResultados finales:")
	print(f"Tiempo requerido para alcanzar {vmax} m/s: {t_exact:.4f} s")
	print(f"Distancia recorrida hasta {vmax} m/s: {s_exact:.4f} m")
	print(f"Aceleración obtenida: {a:.4f} m/s^2")


if __name__ == "__main__":
	try:
		masa = float(input("Ingrese la masa del vehículo (kg): ").strip())
		fuerza = float(input("Ingrese la fuerza aplicada (N): ").strip())
		if masa <= 0 or fuerza <= 0:
			print("La masa y la fuerza deben ser números positivos mayores que cero.")
		else:
			simulate_acceleration(masa, fuerza)
	except Exception:
		print("Entrada inválida. Asegúrese de ingresar números válidos.")

