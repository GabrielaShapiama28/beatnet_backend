# from fastapi import FastAPI
# from api.routes import router as api_router
# from models.graph import SongGraph
# from services.data_service import load_and_clean_dataset
# import networkx as nx
# import matplotlib.pyplot as plt

# def mostrar_grafo(grafo):
#     G = nx.Graph()
#     for u in grafo:
#         G.add_node(u)
#         for v, w in grafo[u].items():
#             G.add_edge(u, v, weight=w)

#     pos = nx.spring_layout(G)
#     plt.figure(figsize=(6,6))
#     nx.draw(G, pos, with_labels=True, node_color="skyblue", node_size=500)
#     edge_labels = nx.get_edge_attributes(G, 'weight')
#     nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
#     plt.show()

# app = FastAPI(
#     title="BEATNET_B",
#     description="API de música con Graphviz y recomendaciones",
#     version="1.0.0"
# )

# # incluir las rutas
# #app.include_router(api_router)
 
# songs = load_and_clean_dataset("data/dataset.json")
# graph = SongGraph()
# for song in songs:
#     graph.add_song(song)
# graph.build_edges()


# mostrar_grafo(graph)

# para correr: uvicorn main:app --reload

"""
Music Recommendation System - Main Application
FastAPI + Algoritmos de Grafos
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
from pathlib import Path

from api.routes import router

# Crear directorios necesarios
Path("data").mkdir(exist_ok=True)
Path("outputs").mkdir(exist_ok=True)

# Inicializar FastAPI
app = FastAPI(
    title="🎵 Music Recommendation API",
    description="""
    Sistema de recomendación de música usando algoritmos de grafos.
    
    **Algoritmos implementados:**
    - **Similitud**: Fuerza Bruta O(n²), Optimizaciones
    - **Ordenamiento**: MergeSort, QuickSort, QuickSelect
    - **Búsqueda en Grafos**: BFS, DFS, Dijkstra
    - **Recomendaciones**: Backtracking para playlists óptimas
    - **Visualización**: Graphviz para representación gráfica
    
    **Pasos para usar:**
    1. POST /load - Cargar datos y construir grafo
    2. GET /songs - Ver canciones disponibles
    3. GET /recommendations/{song_id} - Obtener recomendaciones
    4. POST /playlist/optimal - Generar playlist óptima
    """,
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir rutas
app.include_router(router, prefix="/api/v1", tags=["Music Recommendations"])

# Manejador de errores global
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    return JSONResponse(
        status_code=500,
        content={"error": "Internal server error", "detail": str(exc)}
    )

# Endpoint de health check
@app.get("/health")
async def health_check():
    return {"status": "healthy", "message": "Music Recommendation API is running"}

# Ejecutar aplicación
if __name__ == "__main__":
    print("""
    ╔════════════════════════════════════════════╗
    ║               BeatNet System              ║
    ║                                            ║
    ║  Algoritmos implementados:                 ║
    ║  ✓ Fuerza Bruta O(n²)                     ║
    ║  ✓ Backtracking para playlists            ║
    ║  ✓ BFS, DFS, Dijkstra                     ║
    ║  ✓ MergeSort, QuickSort, QuickSelect      ║
    ║  ✓ Visualización con Graphviz             ║
    ║                                            ║
    ║  Documentación: http://localhost:8000/docs ║
    ╚════════════════════════════════════════════╝
    """)
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )