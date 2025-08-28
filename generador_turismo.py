#!/usr/bin/env python3
"""
Generador Avanzado de Contenido Turístico con LTX-Video
Perfecto para crear videos promocionales de paquetes turísticos
"""

import os
import sys
import json
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional

# Agregar el directorio actual al path
sys.path.insert(0, str(Path(__file__).parent))

from ltx_video.inference import infer, InferenceConfig

class GeneradorTurismo:
    """Clase para generar contenido turístico personalizado"""
    
    def __init__(self):
        self.templates = {
            "playa_tropical": {
                "prompt": "Una hermosa playa tropical con aguas cristalinas azules, palmeras moviéndose suavemente con la brisa, olas rompiendo en la orilla, cielo despejado con nubes blancas, vista panorámica de la costa, perfecta para vacaciones",
                "tags": ["playa", "tropical", "vacaciones", "relax"]
            },
            "montaña_aventura": {
                "prompt": "Impresionantes montañas nevadas con senderos de hiking, excursionistas caminando por rutas escénicas, cascadas cristalinas cayendo, bosques verdes, vistas panorámicas desde miradores, perfecto para aventuras al aire libre",
                "tags": ["montaña", "aventura", "hiking", "naturaleza"]
            },
            "ciudad_historica": {
                "prompt": "Hermosa ciudad histórica con arquitectura colonial, calles empedradas, plazas llenas de vida, cafés al aire libre, monumentos antiguos, gente caminando y disfrutando, ambiente cultural vibrante",
                "tags": ["ciudad", "histórica", "cultura", "arquitectura"]
            },
            "selva_amazonica": {
                "prompt": "Selva amazónica exuberante con vegetación densa, ríos serpenteantes, vida silvestre tropical, cascadas ocultas, árboles gigantes, luz filtrada por el dosel, aventura en la naturaleza salvaje",
                "tags": ["selva", "amazonas", "naturaleza", "aventura"]
            },
            "isla_exotica": {
                "prompt": "Isla exótica paradisíaca con playas de arena blanca, aguas turquesas transparentes, arrecifes de coral coloridos, barcos de vela en el horizonte, atardeceres dorados, escape perfecto del mundo",
                "tags": ["isla", "paradisíaca", "coral", "escape"]
            }
        }
        
        self.configs_modelos = {
            "rapido": "configs/ltxv-2b-0.9.8-distilled.yaml",
            "calidad": "configs/ltxv-13b-0.9.8-distilled.yaml",
            "ultra_rapido": "configs/ltxv-2b-0.9.8-distilled-fp8.yaml"
        }
    
    def generar_video(self, 
                      template: str,
                      prompt_personalizado: Optional[str] = None,
                      calidad: str = "rapido",
                      duracion_segundos: float = 3.0,
                      resolucion: str = "hd",
                      seed: int = None) -> str:
        """
        Genera un video turístico personalizado
        
        Args:
            template: Nombre del template a usar
            prompt_personalizado: Prompt personalizado (opcional)
            calidad: "rapido", "calidad", o "ultra_rapido"
            duracion_segundos: Duración del video en segundos
            resolucion: "sd", "hd", o "4k"
            seed: Semilla para reproducibilidad
        
        Returns:
            Ruta del archivo generado
        """
        
        # Validar template
        if template not in self.templates:
            raise ValueError(f"Template '{template}' no válido. Opciones: {list(self.templates.keys())}")
        
        # Validar calidad
        if calidad not in self.configs_modelos:
            raise ValueError(f"Calidad '{calidad}' no válida. Opciones: {list(self.configs_modelos.keys())}")
        
        # Configurar resolución
        resoluciones = {
            "sd": (640, 352),
            "hd": (1216, 704),
            "4k": (1920, 1080)
        }
        
        if resolucion not in resoluciones:
            raise ValueError(f"Resolución '{resolucion}' no válida. Opciones: {list(resoluciones.keys())}")
        
        width, height = resoluciones[resolucion]
        
        # Calcular frames (30 FPS)
        num_frames = int(duracion_segundos * 30)
        
        # Usar prompt personalizado o template
        prompt = prompt_personalizado or self.templates[template]["prompt"]
        
        # Generar nombre de archivo único
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        nombre_archivo = f"turismo_{template}_{resolucion}_{timestamp}.mp4"
        output_path = f"outputs/{nombre_archivo}"
        
        # Configurar inferencia
        config = InferenceConfig(
            pipeline_config=self.configs_modelos[calidad],
            prompt=prompt,
            height=height,
            width=width,
            num_frames=num_frames,
            output_path=output_path,
            seed=seed or 42
        )
        
        print(f"🎬 Generando video turístico: {template}")
        print(f"📝 Prompt: {prompt[:100]}...")
        print(f"🎥 Resolución: {width}x{height}")
        print(f"⏱️  Duración: {duracion_segundos}s ({num_frames} frames)")
        print(f"⚡ Calidad: {calidad}")
        print(f"💾 Output: {output_path}")
        
        # Generar video
        infer(config)
        
        print(f"✅ ¡Video generado exitosamente!")
        return output_path
    
    def listar_templates(self):
        """Lista todos los templates disponibles"""
        print("🎯 Templates disponibles:")
        for nombre, info in self.templates.items():
            print(f"  • {nombre}: {info['prompt'][:80]}...")
            print(f"    Tags: {', '.join(info['tags'])}")
            print()
    
    def crear_paquete_turistico(self, destino: str, duracion: float = 5.0) -> List[str]:
        """
        Crea un paquete completo de videos para un destino turístico
        
        Args:
            destino: Nombre del destino
            duracion: Duración de cada video en segundos
        
        Returns:
            Lista de archivos generados
        """
        print(f"🌍 Creando paquete turístico para: {destino}")
        print("=" * 60)
        
        archivos_generados = []
        
        # Generar videos para diferentes aspectos del destino
        aspectos = {
            "vista_general": f"Vista panorámica de {destino}, mostrando los paisajes más impresionantes y puntos de referencia principales",
            "actividades": f"Personas disfrutando actividades turísticas en {destino}, como tours, excursiones y experiencias locales",
            "gastronomia": f"Platos típicos y restaurantes de {destino}, mostrando la rica cultura culinaria local",
            "hospedaje": f"Hoteles y alojamientos de lujo en {destino}, con vistas espectaculares y comodidades premium"
        }
        
        for aspecto, prompt in aspectos.items():
            try:
                archivo = self.generar_video(
                    template="ciudad_historica",  # Usar como base
                    prompt_personalizado=prompt,
                    calidad="rapido",
                    duracion_segundos=duracion,
                    resolucion="hd"
                )
                archivos_generados.append(archivo)
                print(f"✅ {aspecto}: {archivo}")
                
            except Exception as e:
                print(f"❌ Error en {aspecto}: {e}")
        
        return archivos_generados

def main():
    """Función principal con menú interactivo"""
    generador = GeneradorTurismo()
    
    print("🏖️  Generador de Contenido Turístico con LTX-Video")
    print("=" * 60)
    
    while True:
        print("\n📋 Opciones disponibles:")
        print("1. Listar templates disponibles")
        print("2. Generar video con template")
        print("3. Generar video personalizado")
        print("4. Crear paquete turístico completo")
        print("5. Salir")
        
        opcion = input("\n🎯 Selecciona una opción (1-5): ").strip()
        
        if opcion == "1":
            generador.listar_templates()
            
        elif opcion == "2":
            generador.listar_templates()
            template = input("🎬 Ingresa el nombre del template: ").strip()
            try:
                archivo = generador.generar_video(template=template)
                print(f"🎉 Video generado: {archivo}")
            except Exception as e:
                print(f"❌ Error: {e}")
                
        elif opcion == "3":
            prompt = input("📝 Ingresa tu prompt personalizado: ").strip()
            calidad = input("⚡ Calidad (rapido/calidad/ultra_rapido) [rapido]: ").strip() or "rapido"
            duracion = float(input("⏱️  Duración en segundos [3.0]: ").strip() or "3.0")
            
            try:
                archivo = generador.generar_video(
                    template="ciudad_historica",
                    prompt_personalizado=prompt,
                    calidad=calidad,
                    duracion_segundos=duracion
                )
                print(f"🎉 Video personalizado generado: {archivo}")
            except Exception as e:
                print(f"❌ Error: {e}")
                
        elif opcion == "4":
            destino = input("🌍 Ingresa el nombre del destino turístico: ").strip()
            duracion = float(input("⏱️  Duración de cada video en segundos [5.0]: ").strip() or "5.0")
            
            try:
                archivos = generador.crear_paquete_turistico(destino, duracion)
                print(f"\n🎉 Paquete turístico completado! {len(archivos)} videos generados:")
                for archivo in archivos:
                    print(f"  📁 {archivo}")
            except Exception as e:
                print(f"❌ Error: {e}")
                
        elif opcion == "5":
            print("👋 ¡Hasta luego! Que tengas éxito con tu proyecto turístico.")
            break
            
        else:
            print("❌ Opción no válida. Por favor selecciona 1-5.")

if __name__ == "__main__":
    main()
