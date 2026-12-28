"""python3 prueba.py: lo que no se puede romper (qué parte sale y cómo se pide la voz)."""
from publicar import gana, siguiente
from voces import cuerpo
f = [{"fecha": "2027-01-01", "carpeta": "001"}, {"fecha": "2027-01-02", "carpeta": "024"}]
assert siguiente([], "2027-01-01") == 1 and siguiente(f, "2027-01-02") is None and siguiente(f, "2027-01-03") == 25
assert gana(3, 3) == "a" and gana(0, 0) == "a" and gana(2, 3) == "b" and gana(4, 3) == "a"
uno = {"direccion": "d", "gemini": {"n": "Sadachbia"}, "cortes": [{"dice": ["n", "m", "Hola."]}, {"dice": ["n", "m", "Chau."]}]}
b = cuerpo(uno, "gemini-3.8-flash-tts"); assert b["generation_config"]["speech_config"] == [{"voice": "Sadachbia"}] and b["input"][0]["content"][0]["text"] == "Hola. Chau."
dos = {**uno, "gemini": {"n": "Puck", "z": "Aoede"}, "cortes": uno["cortes"] + [{"dice": ["z", "m", "Eh."]}]}
assert len(cuerpo(dos, "gemini-3.8-flash-tts")["input"][0]["content"]) == 3 and "z: Eh." in cuerpo(dos, "gemini-3.1-flash-tts-preview")["input"]
try: cuerpo({**uno, "gemini": {"x": "Puck"}}, "gemini-3.8-flash-tts"); raise SystemExit("aceptó un personaje sin voz")
except AssertionError: pass
print("bien")
