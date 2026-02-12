import tkinter as tk
from tkinter import ttk, messagebox, font, scrolledtext
from datetime import datetime
import os
from PIL import Image, ImageTk
import sys
import io

# Configurar la salida de consola para UTF-8 en Windows
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# ==================== CONFIGURACIÓN DE IMÁGENES ====================
BASE_IMAGE_PATH = "Imagenes"

if not os.path.exists(BASE_IMAGE_PATH):
    print(f"⚠️ Advertencia: La carpeta '{BASE_IMAGE_PATH}' no existe.")
    BASE_IMAGE_PATH = None

# ==================== DATOS DEL PRODUCTO ====================
PRODUCTOS = [
    {"nombre": "Hamburguesa Doble", "precio": 18000, "categoria": "comida", 
     "descripcion": "Doble carne, queso, lechuga, tomate", "color": "#FF6B6B", 
     "emoji": "🍔", "imagen": "hamburguesa.png"},
    {"nombre": "Pizza Personal", "precio": 15000, "categoria": "comida",
     "descripcion": "Pepperoni, champiñones, extra queso", "color": "#FFA726", 
     "emoji": "🍕", "imagen": "pizza.png"},
    {"nombre": "Hot Dog Especial", "precio": 12000, "categoria": "comida",
     "descripcion": "Salchicha premium con toppings especiales", "color": "#FF7043", 
     "emoji": "🌭", "imagen": "hotdog.png"},
    {"nombre": "Tacos x3", "precio": 14000, "categoria": "comida",
     "descripcion": "Tres tacos de res con salsa especial", "color": "#66BB6A", 
     "emoji": "🌮", "imagen": "tacos.png"},
    {"nombre": "Papas Fritas Grandes", "precio": 8000, "categoria": "comida",
     "descripcion": "Porción grande con salsa a elección", "color": "#FFCA28", 
     "emoji": "🍟", "imagen": "papas.png"},
    {"nombre": "Alitas de Pollo", "precio": 16000, "categoria": "comida",
     "descripcion": "10 piezas con salsa BBQ o Buffalo", "color": "#EF5350", 
     "emoji": "🍗", "imagen": "alitas.png"},
    {"nombre": "Coca-Cola 500ml", "precio": 3000, "categoria": "bebida",
     "descripcion": "Refresco de cola tamaño mediano", "color": "#C62828", 
     "emoji": "🥤", "imagen": "cocacola.png"},
    {"nombre": "Jugo Natural", "precio": 3500, "categoria": "bebida",
     "descripcion": "Jugo de naranja o frutas tropicales", "color": "#FF9800", 
     "emoji": "🧃", "imagen": "jugos.png"},
    {"nombre": "Agua Mineral", "precio": 2000, "categoria": "bebida",
     "descripcion": "Agua purificada 600ml", "color": "#29B6F6", 
     "emoji": "💧", "imagen": "agua.png"},
    {"nombre": "Té Helado", "precio": 2500, "categoria": "bebida",
     "descripcion": "Té verde o negro con limón", "color": "#43A047", 
     "emoji": "🍵", "imagen": "te.png"},
    {"nombre": "Helado de Vainilla", "precio": 5000, "categoria": "postre",
     "descripcion": "Helado artesanal con toppings", "color": "#FFF176", 
     "emoji": "🍦", "imagen": "helado.png"},
    {"nombre": "Brownie con Helado", "precio": 7000, "categoria": "postre",
     "descripcion": "Brownie caliente con helado de vainilla", "color": "#8D6E63", 
     "emoji": "🧁", "imagen": "brownihelado.png"},
    {"nombre": "Torta de Chocolate", "precio": 6000, "categoria": "postre",
     "descripcion": "Porción de torta triple chocolate", "color": "#5D4037", 
     "emoji": "🍰", "imagen": "tortachoc.png"},
    {"nombre": "Flan de Caramelo", "precio": 4500, "categoria": "postre",
     "descripcion": "Flan casero con caramelo", "color": "#FFCC80", 
     "emoji": "🍮", "imagen": "flan.png"}
]

ZONAS = {
    "Zona A - $5,000": 5000,
    "Zona B - $8,000": 8000,
    "Zona C - $12,000": 12000
}

METODOS_PAGO = [
    ("Efectivo", "💰 Efectivo"),
    ("Tarjeta de Crédito", "💳 Tarjeta Crédito"),
    ("Tarjeta Débito", "💳 Tarjeta Débito"),
    ("Transferencia", "📱 Transferencia")
]

class DomiFlashApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🚀 FAST FOOD POS - DomiFlash")
        
        # Obtener dimensiones de pantalla
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        
        # Usar tamaño adecuado
        window_width = 1200
        window_height = 700
        
        # Centrar ventana
        center_x = int(screen_width/2 - window_width/2)
        center_y = int(screen_height/2 - window_height/2)
        
        self.root.geometry(f'{window_width}x{window_height}+{center_x}+{center_y}')
        self.root.minsize(1000, 600)
        
        # Permitir redimensionamiento
        self.root.resizable(True, True)
        
        # Diccionario para almacenar imágenes cargadas
        self.imagenes_cargadas = {}
        
        # Cargar logo si existe
        self.logo_img = None
        if BASE_IMAGE_PATH and os.path.exists(os.path.join(BASE_IMAGE_PATH, "logo.png")):
            try:
                logo_path = os.path.join(BASE_IMAGE_PATH, "logo.png")
                original_logo = Image.open(logo_path)
                original_logo = original_logo.resize((80, 80), Image.Resampling.LANCZOS)
                self.logo_img = ImageTk.PhotoImage(original_logo)
            except Exception as e:
                print(f"⚠️ Error cargando logo: {e}")
                self.logo_img = None
        
        # Configuración de colores modernos
        self.colors = {
            "primary": "#1A5276",
            "secondary": "#2C3E50",
            "accent": "#E74C3C",
            "success": "#27AE60",
            "warning": "#F39C12",
            "info": "#3498DB",
            "light": "#ECF0F1",
            "dark": "#2C3E50",
            "background": "#1B2631",
            "card_bg": "#34495E",
            "text_light": "#FFFFFF",
            "text_dark": "#2C3E50"
        }
        
        self.root.configure(bg=self.colors["background"])
        
        # Variables de estado
        self.carrito = []
        self.subtotal_var = tk.StringVar(value="$0")
        self.descuentos_var = tk.StringVar(value="$0")
        self.domicilio_var = tk.StringVar(value="$0")
        self.total_var = tk.StringVar(value="$0")
        self.promos_aplicadas = []
        
        # Variables para controles de cantidad
        self.cantidades_vars = {}
        
        # Variables de configuración
        self.zona_var = tk.StringVar(value="Zona A - $5,000")
        self.pago_var = tk.StringVar(value="Efectivo")
        self.cupon_var = tk.StringVar()
        self.hora_var = tk.StringVar()
        
        # Configurar horas disponibles (de 10:00 a 22:00)
        self.horas_disponibles = [f"{h:02d}:00" for h in range(10, 23)]
        self.hora_var.set("19:00")
        
        # Configurar estilos personalizados
        self.setup_styles()
        
        # Crear interfaz principal
        self.setup_ui()
        
    def setup_styles(self):
        """Configurar estilos personalizados"""
        self.custom_font = ("Segoe UI", 10)
        self.title_font = ("Segoe UI", 22, "bold")
        self.product_font = ("Segoe UI", 12, "bold")
        self.price_font = ("Segoe UI", 13, "bold")
        
    def load_image(self, image_name):
        """Cargar y redimensionar una imagen"""
        if not BASE_IMAGE_PATH:
            return None
            
        try:
            image_path = os.path.join(BASE_IMAGE_PATH, image_name)
            if os.path.exists(image_path):
                if image_name in self.imagenes_cargadas:
                    return self.imagenes_cargadas[image_name]
                
                original_img = Image.open(image_path)
                original_img.thumbnail((100, 100), Image.Resampling.LANCZOS)
                photo_img = ImageTk.PhotoImage(original_img)
                self.imagenes_cargadas[image_name] = photo_img
                return photo_img
        except Exception as e:
            print(f"⚠️ Error cargando imagen {image_name}: {e}")
        
        return None
        
    def setup_ui(self):
        """Configurar la interfaz de usuario principal - VERSIÓN SIMPLIFICADA Y CORREGIDA"""
        # Frame principal
        main_frame = tk.Frame(self.root, bg=self.colors["background"])
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Header
        header_frame = self.create_header(main_frame)
        header_frame.pack(fill="x", pady=(0, 10))
        
        # Contenedor principal con PanedWindow (CORREGIDO)
        self.paned_window = tk.PanedWindow(main_frame, orient="horizontal", 
                                          bg=self.colors["background"],
                                          sashwidth=8, sashrelief="raised",
                                          showhandle=True)
        self.paned_window.pack(fill="both", expand=True, pady=10)
        
        # ========== COLUMNA IZQUIERDA - MENÚ ==========
        left_container = tk.Frame(self.paned_window, bg=self.colors["background"])
        
        # Título del menú
        menu_title = tk.Label(left_container, 
                            text="📋 MENÚ DE PRODUCTOS (14 ITEMS)", 
                            font=("Segoe UI", 16, "bold"),
                            bg=self.colors["background"], fg=self.colors["light"])
        menu_title.pack(anchor="w", pady=(0, 10), padx=5)
        
        # Frame para tarjetas de productos (CON SCROLL)
        menu_canvas_container = tk.Frame(left_container, bg=self.colors["background"])
        menu_canvas_container.pack(fill="both", expand=True)
        
        # Canvas con scrollbar
        menu_canvas = tk.Canvas(menu_canvas_container, bg=self.colors["background"], 
                               highlightthickness=0)
        menu_scrollbar = ttk.Scrollbar(menu_canvas_container, orient="vertical", 
                                      command=menu_canvas.yview)
        self.menu_frame = tk.Frame(menu_canvas, bg=self.colors["background"])
        
        self.menu_frame.bind(
            "<Configure>",
            lambda e: menu_canvas.configure(scrollregion=menu_canvas.bbox("all"))
        )
        
        menu_canvas.create_window((0, 0), window=self.menu_frame, anchor="nw")
        menu_canvas.configure(yscrollcommand=menu_scrollbar.set)
        
        menu_canvas.pack(side="left", fill="both", expand=True)
        menu_scrollbar.pack(side="right", fill="y")
        
        # Crear tarjetas de productos
        self.create_product_cards()
        
        # ========== COLUMNA DERECHA - CARRITO ==========
        right_container = tk.Frame(self.paned_window, bg=self.colors["background"])
        
        # Frame con scroll para el carrito
        cart_canvas = tk.Canvas(right_container, bg=self.colors["background"], 
                               highlightthickness=0)
        cart_scrollbar = ttk.Scrollbar(right_container, orient="vertical", 
                                      command=cart_canvas.yview)
        cart_content_frame = tk.Frame(cart_canvas, bg=self.colors["background"])
        
        cart_content_frame.bind(
            "<Configure>",
            lambda e: cart_canvas.configure(scrollregion=cart_canvas.bbox("all"))
        )
        
        cart_canvas.create_window((0, 0), window=cart_content_frame, anchor="nw")
        cart_canvas.configure(yscrollcommand=cart_scrollbar.set)
        
        cart_canvas.pack(side="left", fill="both", expand=True)
        cart_scrollbar.pack(side="right", fill="y")
        
        # Crear contenido del carrito
        self.create_cart_content(cart_content_frame)
        
        # Agregar paneles al PanedWindow
        self.paned_window.add(left_container)
        self.paned_window.add(right_container)
        
        # Configurar proporciones iniciales
        self.paned_window.paneconfig(left_container, minsize=650, width=650)
        self.paned_window.paneconfig(right_container, minsize=450, width=450)
        
        # Footer
        footer_frame = self.create_footer(main_frame)
        footer_frame.pack(fill="x", pady=(10, 0))
        
    def create_product_cards(self):
        """Crear todas las tarjetas de productos - VERSIÓN CORREGIDA (usa pack)"""
        # Frame contenedor para las tarjetas
        cards_container = tk.Frame(self.menu_frame, bg=self.colors["background"])
        cards_container.pack(fill="both", expand=True, padx=5)
        
        # Organizar productos en una cuadrícula usando frame dentro de frame
        for i in range(0, len(PRODUCTOS), 2):
            row_frame = tk.Frame(cards_container, bg=self.colors["background"])
            row_frame.pack(fill="x", pady=5)
            
            # Producto izquierdo
            if i < len(PRODUCTOS):
                left_card = tk.Frame(row_frame, bg=self.colors["background"])
                left_card.pack(side="left", fill="both", expand=True, padx=(0, 5))
                self.create_product_card(left_card, PRODUCTOS[i])
            
            # Producto derecho
            if i + 1 < len(PRODUCTOS):
                right_card = tk.Frame(row_frame, bg=self.colors["background"])
                right_card.pack(side="right", fill="both", expand=True, padx=(5, 0))
                self.create_product_card(right_card, PRODUCTOS[i + 1])
        
    def create_product_card(self, parent, producto):
        """Crear tarjeta de producto individual"""
        # Frame principal de la tarjeta
        card = tk.Frame(parent, bg=self.colors["card_bg"],
                       relief="ridge", bd=1, padx=12, pady=12,
                       highlightbackground=producto["color"], highlightthickness=1)
        card.pack(fill="both", expand=True)
        
        # Contenedor principal
        main_container = tk.Frame(card, bg=card["bg"])
        main_container.pack(fill="both", expand=True)
        
        # Fila superior: Emoji/Imagen y nombre
        top_frame = tk.Frame(main_container, bg=card["bg"])
        top_frame.pack(fill="x", pady=(0, 8))
        
        # Emoji o imagen
        img = self.load_image(producto["imagen"])
        if img:
            img_label = tk.Label(top_frame, image=img, bg=card["bg"])
            img_label.pack(side="left", padx=(0, 10))
        else:
            emoji_label = tk.Label(top_frame, text=producto["emoji"], 
                                 font=("Segoe UI", 24), bg=card["bg"], 
                                 fg=producto["color"])
            emoji_label.pack(side="left", padx=(0, 10))
        
        # Información del producto
        info_frame = tk.Frame(top_frame, bg=card["bg"])
        info_frame.pack(side="left", fill="both", expand=True)
        
        # Nombre y categoría
        name_frame = tk.Frame(info_frame, bg=card["bg"])
        name_frame.pack(fill="x")
        
        tk.Label(name_frame, text=producto["nombre"], 
                font=("Segoe UI", 11, "bold"), bg=card["bg"], 
                fg=self.colors["light"], anchor="w").pack(side="left")
        
        cat_label = tk.Label(name_frame, 
                           text=f" ({producto['categoria'].title()})",
                           font=("Segoe UI", 8), bg=card["bg"], 
                           fg=producto["color"])
        cat_label.pack(side="left", padx=(5, 0))
        
        # Descripción
        tk.Label(info_frame, text=producto["descripcion"], 
                font=("Segoe UI", 9), bg=card["bg"], 
                fg="#CCCCCC", anchor="w", justify="left", 
                wraplength=180).pack(anchor="w", pady=(3, 0))
        
        # Fila inferior: Precio y controles
        bottom_frame = tk.Frame(main_container, bg=card["bg"])
        bottom_frame.pack(fill="x", pady=(8, 0))
        
        # Precio
        price_frame = tk.Frame(bottom_frame, bg=card["bg"])
        price_frame.pack(side="left", fill="y")
        
        tk.Label(price_frame, text=f"${producto['precio']:,}", 
                font=("Segoe UI", 13, "bold"), bg=card["bg"], 
                fg=self.colors["success"]).pack(anchor="w")
        
        # Controles de cantidad
        controls_frame = tk.Frame(bottom_frame, bg=card["bg"])
        controls_frame.pack(side="right")
        
        # Cantidad
        qty_var = tk.StringVar(value="1")
        self.cantidades_vars[producto["nombre"]] = qty_var
        
        qty_spinbox = tk.Spinbox(controls_frame, from_=1, to=50, width=6,
                                textvariable=qty_var, font=("Segoe UI", 9),
                                bg=self.colors["light"], fg=self.colors["dark"],
                                relief="flat", bd=1, justify="center")
        qty_spinbox.pack(side="left", padx=(0, 8))
        
        # Botón Agregar
        add_btn = tk.Button(controls_frame, text="➕ AGREGAR",
                          bg=producto["color"], fg="white",
                          font=("Segoe UI", 9, "bold"),
                          relief="flat", padx=12, pady=5,
                          command=lambda p=producto, v=qty_var: self.agregar_item(p, v))
        add_btn.pack(side="left")
        
    def create_cart_content(self, parent):
        """Crear contenido del carrito"""
        # Sección del carrito
        cart_section = tk.LabelFrame(parent, 
                                   text="🛒 PRODUCTOS EN EL CARRITO", 
                                   font=("Segoe UI", 14, "bold"),
                                   bg=self.colors["card_bg"], fg=self.colors["light"],
                                   padx=15, pady=15)
        cart_section.pack(fill="both", expand=True, pady=(0, 10))
        
        # Listbox para el carrito
        cart_container = tk.Frame(cart_section, bg=self.colors["card_bg"])
        cart_container.pack(fill="both", expand=True, pady=(10, 0))
        
        self.cart_listbox = tk.Listbox(cart_container, 
                                      bg="#F8F9FA", 
                                      fg=self.colors["dark"],
                                      font=("Segoe UI", 10),
                                      height=8,
                                      selectbackground=self.colors["accent"])
        
        cart_scrollbar = ttk.Scrollbar(cart_container)
        self.cart_listbox.configure(yscrollcommand=cart_scrollbar.set)
        cart_scrollbar.configure(command=self.cart_listbox.yview)
        
        self.cart_listbox.pack(side="left", fill="both", expand=True)
        cart_scrollbar.pack(side="right", fill="y")
        
        # Botones del carrito
        cart_buttons = tk.Frame(cart_section, bg=self.colors["card_bg"])
        cart_buttons.pack(fill="x", pady=(10, 0))
        
        tk.Button(cart_buttons, text="🗑️ VACIAR CARRITO", 
                 bg=self.colors["accent"], fg="white",
                 font=("Segoe UI", 10, "bold"),
                 relief="flat", padx=15, pady=8,
                 command=self.vaciar_carrito).pack(side="left", padx=(0, 10))
        
        tk.Button(cart_buttons, text="📋 VER DETALLES", 
                 bg=self.colors["warning"], fg="white",
                 font=("Segoe UI", 10, "bold"),
                 relief="flat", padx=15, pady=8,
                 command=self.mostrar_detalles_carrito).pack(side="left")
        
        # Sección de configuración
        config_section = tk.LabelFrame(parent, 
                                     text="⚙️ CONFIGURACIÓN DEL PEDIDO", 
                                     font=("Segoe UI", 14, "bold"),
                                     bg=self.colors["card_bg"], fg=self.colors["light"],
                                     padx=15, pady=15)
        config_section.pack(fill="x", pady=(0, 10))
        
        self.create_config_widgets(config_section)
        
        # Sección de promociones
        promo_section = tk.LabelFrame(parent, 
                                    text="🎁 PROMOCIONES ACTIVAS", 
                                    font=("Segoe UI", 14, "bold"),
                                    bg=self.colors["card_bg"], fg=self.colors["light"],
                                    padx=15, pady=15)
        promo_section.pack(fill="x", pady=(0, 10))
        
        self.create_promo_widgets(promo_section)
        
        # Sección de totales
        total_section = tk.LabelFrame(parent, 
                                    text="💰 TOTALES", 
                                    font=("Segoe UI", 14, "bold"),
                                    bg=self.colors["card_bg"], fg=self.colors["light"],
                                    padx=15, pady=15)
        total_section.pack(fill="x", pady=(0, 10))
        
        self.create_total_widgets(total_section)
        
        # Botones de acción
        action_frame = tk.Frame(parent, bg=self.colors["background"])
        action_frame.pack(fill="x", pady=(0, 10))
        
        tk.Button(action_frame, text="🔄 RECALCULAR", 
                 bg=self.colors["warning"], fg="white",
                 font=("Segoe UI", 11, "bold"),
                 relief="flat", padx=20, pady=10,
                 command=self.calcular_total).pack(side="left", padx=(0, 10))
        
        tk.Button(action_frame, text="🧾 GENERAR TICKET", 
                 bg=self.colors["info"], fg="white",
                 font=("Segoe UI", 11, "bold"),
                 relief="flat", padx=20, pady=10,
                 command=self.generar_ticket).pack(side="left", padx=(0, 10))
        
        tk.Button(action_frame, text="✅ FINALIZAR COMPRA", 
                 bg=self.colors["success"], fg="white",
                 font=("Segoe UI", 11, "bold"),
                 relief="flat", padx=20, pady=10,
                 command=self.finalizar_compra).pack(side="right")
        
    def create_header(self, parent):
        """Crear el header de la aplicación"""
        header = tk.Frame(parent, bg=self.colors["primary"], height=80)
        header.pack_propagate(False)
        
        # Logo y título
        logo_frame = tk.Frame(header, bg=self.colors["primary"])
        logo_frame.pack(side="left", fill="y", pady=15, padx=15)
        
        if self.logo_img:
            logo_label = tk.Label(logo_frame, image=self.logo_img, 
                                 bg=self.colors["primary"])
            logo_label.pack(side="left", padx=(0, 15))
        else:
            logo_text = tk.Label(logo_frame, text="🍔🚀", font=("Segoe UI", 28), 
                               bg=self.colors["primary"], fg=self.colors["light"])
            logo_text.pack(side="left", padx=(0, 15))
        
        title_frame = tk.Frame(logo_frame, bg=self.colors["primary"])
        title_frame.pack(side="left", fill="y")
        
        title = tk.Label(title_frame, text="DOMIFLASH", font=("Segoe UI", 20, "bold"),
                        bg=self.colors["primary"], fg=self.colors["light"])
        title.pack()
        
        subtitle = tk.Label(title_frame, text="Sistema de Pedidos con Promociones",
                          font=("Segoe UI", 11), bg=self.colors["primary"], 
                          fg=self.colors["warning"])
        subtitle.pack()
        
        # Información de hora
        time_frame = tk.Frame(header, bg=self.colors["primary"])
        time_frame.pack(side="right", fill="y", pady=15, padx=15)
        
        current_time = datetime.now().strftime("%H:%M:%S")
        time_label = tk.Label(time_frame, text=f"🕒 {current_time}", 
                            font=("Segoe UI", 12, "bold"), bg=self.colors["primary"], 
                            fg=self.colors["light"])
        time_label.pack()
        
        date_label = tk.Label(time_frame, text=datetime.now().strftime("%d/%m/%Y"),
                            font=("Segoe UI", 10), bg=self.colors["primary"], 
                            fg=self.colors["light"])
        date_label.pack()
        
        return header

    def create_config_widgets(self, parent):
        """Crear widgets de configuración"""
        # Usar grid para mejor alineación
        parent.grid_columnconfigure(1, weight=1)
        
        # Cupón
        tk.Label(parent, text="🎫 CUPÓN:", bg=parent["bg"], 
                fg=self.colors["light"], font=("Segoe UI", 10)).grid(row=0, column=0, 
                                                                    sticky="w", pady=6)
        tk.Entry(parent, textvariable=self.cupon_var,
                font=("Segoe UI", 10), bg=self.colors["light"],
                fg=self.colors["dark"], relief="flat", bd=1, width=20).grid(row=0, column=1, 
                                                                           sticky="w", padx=(10, 0), pady=6)
        
        # Hora
        tk.Label(parent, text="🕐 HORA:", bg=parent["bg"], 
                fg=self.colors["light"], font=("Segoe UI", 10)).grid(row=1, column=0, 
                                                                    sticky="w", pady=6)
        ttk.Combobox(parent, textvariable=self.hora_var,
                    values=self.horas_disponibles,
                    font=("Segoe UI", 10), state="readonly", width=18).grid(row=1, column=1, 
                                                                           sticky="w", padx=(10, 0), pady=6)
        
        # Zona
        tk.Label(parent, text="📍 ZONA:", bg=parent["bg"], 
                fg=self.colors["light"], font=("Segoe UI", 10)).grid(row=2, column=0, 
                                                                    sticky="w", pady=6)
        
        zonas_frame = tk.Frame(parent, bg=parent["bg"])
        zonas_frame.grid(row=2, column=1, sticky="w", padx=(10, 0), pady=6)
        
        for zona in ZONAS:
            rb = tk.Radiobutton(zonas_frame, text=zona, variable=self.zona_var,
                               value=zona, bg=parent["bg"], fg=self.colors["light"],
                               font=("Segoe UI", 9))
            rb.pack(side="left", padx=(0, 8))
        
        # Método de pago
        tk.Label(parent, text="💳 PAGO:", bg=parent["bg"], 
                fg=self.colors["light"], font=("Segoe UI", 10)).grid(row=3, column=0, 
                                                                    sticky="w", pady=6)
        
        pago_frame = tk.Frame(parent, bg=parent["bg"])
        pago_frame.grid(row=3, column=1, sticky="w", padx=(10, 0), pady=6)
        
        for texto, valor in METODOS_PAGO:
            rb = tk.Radiobutton(pago_frame, text=texto.split()[0], variable=self.pago_var,
                               value=valor, bg=parent["bg"], fg=self.colors["light"],
                               font=("Segoe UI", 9))
            rb.pack(side="left", padx=(0, 8))

    def create_promo_widgets(self, parent):
        """Crear widgets de promociones"""
        promos_info = [
            ("🍔🥤 COMBO BEBIDA", "2+ comidas + 1 bebida = 10% descuento"),
            ("🍰 POSTRE GRATIS", "Compra ≥ $60,000 con postre = postre gratis"),
            ("🎫 CUPÓN DOMI20", "20% descuento (18-21h + tarjeta)"),
            ("🚚 ENVÍO GRATIS", "Compra ≥ $80,000 = domicilio gratis")
        ]
        
        for titulo, desc in promos_info:
            promo_frame = tk.Frame(parent, bg=parent["bg"])
            promo_frame.pack(fill="x", pady=4)
            
            tk.Label(promo_frame, text="✓", bg=parent["bg"], 
                    fg=self.colors["success"], font=("Segoe UI", 12, "bold")).pack(side="left", padx=(0, 8))
            
            content_frame = tk.Frame(promo_frame, bg=parent["bg"])
            content_frame.pack(side="left", fill="x", expand=True)
            
            tk.Label(content_frame, text=titulo, bg=parent["bg"], 
                    fg=self.colors["warning"], font=("Segoe UI", 9, "bold")).pack(anchor="w")
            
            tk.Label(content_frame, text=desc, bg=parent["bg"], 
                    fg="#CCCCCC", font=("Segoe UI", 8)).pack(anchor="w")

    def create_total_widgets(self, parent):
        """Crear widgets de totales"""
        parent.grid_columnconfigure(1, weight=1)
        
        rows = [
            ("SUBTOTAL:", self.subtotal_var, "light"),
            ("DESCUENTOS:", self.descuentos_var, "warning"),
            ("DOMICILIO:", self.domicilio_var, "info"),
        ]
        
        for i, (label, var, color) in enumerate(rows):
            tk.Label(parent, text=label, bg=parent["bg"], 
                    fg=self.colors["light"], font=("Segoe UI", 11)).grid(row=i, column=0, 
                                                                        sticky="w", pady=4, padx=5)
            tk.Label(parent, textvariable=var, bg=parent["bg"], 
                    fg=self.colors[color], font=("Segoe UI", 11, "bold")).grid(row=i, column=1, 
                                                                              sticky="e", pady=4, padx=5)
        
        # Separador
        separator = tk.Frame(parent, height=2, bg=self.colors["accent"])
        separator.grid(row=3, column=0, columnspan=2, sticky="ew", pady=8)
        
        # Total
        tk.Label(parent, text="TOTAL:", bg=parent["bg"], 
                fg=self.colors["light"], font=("Segoe UI", 14, "bold")).grid(row=4, column=0, 
                                                                            sticky="w", pady=6, padx=5)
        tk.Label(parent, textvariable=self.total_var, bg=parent["bg"], 
                fg=self.colors["success"], font=("Segoe UI", 16, "bold")).grid(row=4, column=1, 
                                                                              sticky="e", pady=6, padx=5)

    def create_footer(self, parent):
        """Crear footer informativo"""
        footer = tk.Frame(parent, bg=self.colors["primary"], height=40)
        footer.pack_propagate(False)
        
        # Información de contacto
        contact_info = "📞 555-1234 | 📧 pedidos@domiflash.com | 🕒 10:00 - 22:00"
        info_label = tk.Label(footer, text=contact_info, bg=self.colors["primary"], 
                            fg=self.colors["light"], font=("Segoe UI", 9))
        info_label.pack(side="left", fill="y", pady=10, padx=15)
        
        # Estado del sistema
        status_text = f"🟢 ACTIVO | Productos: {len(PRODUCTOS)} | Carrito: {len(self.carrito)}"
        status_label = tk.Label(footer, text=status_text, 
                              bg=self.colors["primary"], fg=self.colors["success"],
                              font=("Segoe UI", 9, "bold"))
        status_label.pack(side="right", fill="y", pady=10, padx=15)
        
        return footer

    # ==================== FUNCIONES DEL CARRITO ====================
    
    def agregar_item(self, producto, qty_var):
        """Agregar item al carrito"""
        try:
            cantidad = int(qty_var.get())
            
            if cantidad <= 0:
                messagebox.showwarning("Cantidad inválida", 
                                      f"⚠️ La cantidad '{cantidad}' es inválida.")
                qty_var.set("1")
                return
            
            if producto['precio'] <= 0:
                messagebox.showerror("ERROR CRÍTICO", 
                                    f"❌ Producto con precio inválido: {producto['nombre']}")
                return
            
            # Buscar si el producto ya está en el carrito
            for item in self.carrito:
                if item['nombre'] == producto['nombre']:
                    item['cantidad'] += cantidad
                    break
            else:
                nuevo_item = producto.copy()
                nuevo_item['cantidad'] = cantidad
                self.carrito.append(nuevo_item)
            
            self.actualizar_carrito()
            qty_var.set("1")
            
            # Actualizar footer
            for widget in self.root.winfo_children():
                if isinstance(widget, tk.Frame) and widget.winfo_height() == 40:
                    widget.destroy()
                    break
            
            # Recrear footer
            main_frame = self.root.winfo_children()[0]
            footer_frame = self.create_footer(main_frame)
            footer_frame.pack(fill="x", pady=(10, 0))
            
            self.mostrar_notificacion(f"✅ {cantidad}x {producto['nombre']} agregado")
            
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese una cantidad válida")

    def actualizar_carrito(self):
        """Actualizar la visualización del carrito"""
        self.cart_listbox.delete(0, tk.END)
        
        if not self.carrito:
            self.cart_listbox.insert(tk.END, "🛒 Carrito vacío")
            self.cart_listbox.insert(tk.END, "Agrega productos del menú!")
            return
        
        for item in self.carrito:
            total_item = item['precio'] * item['cantidad']
            texto = f"{item['cantidad']}x {item['nombre'][:20]}... - ${total_item:,}"
            self.cart_listbox.insert(tk.END, texto)

    def mostrar_notificacion(self, mensaje):
        """Mostrar notificación temporal"""
        notification = tk.Toplevel(self.root)
        notification.overrideredirect(True)
        notification.configure(bg=self.colors["success"])
        
        label = tk.Label(notification, text=mensaje, bg=self.colors["success"], 
                        fg="white", font=("Segoe UI", 10, "bold"), padx=20, pady=10)
        label.pack()
        
        # Posicionar notificación
        x = self.root.winfo_x() + 50
        y = self.root.winfo_y() + 50
        notification.geometry(f"+{x}+{y}")
        
        # Auto-cerrar después de 2 segundos
        notification.after(2000, notification.destroy)

    # ==================== FUNCIONES OBLIGATORIAS ====================
    
    def mostrar_detalles_carrito(self):
        """Mostrar detalles ampliados del carrito"""
        if not self.carrito:
            messagebox.showinfo("Carrito vacío", "No hay productos en el carrito.")
            return
        
        detalles = "📋 DETALLES DEL CARRITO\n"
        detalles += "=" * 40 + "\n\n"
        
        subtotal = 0
        categorias = {"comida": 0, "bebida": 0, "postre": 0}
        
        for item in self.carrito:
            total_item = item['precio'] * item['cantidad']
            detalles += f"• {item['cantidad']}x {item['nombre']}\n"
            detalles += f"  ${item['precio']:,} c/u = ${total_item:,}\n\n"
            
            subtotal += total_item
            categorias[item['categoria']] += item['cantidad']
        
        detalles += "-" * 40 + "\n"
        detalles += f"📊 RESUMEN:\n"
        detalles += f"• Subtotal: ${subtotal:,}\n"
        detalles += f"• Total items: {sum(item['cantidad'] for item in self.carrito)}\n"
        detalles += f"• Productos únicos: {len(self.carrito)}\n"
        detalles += f"• Comidas: {categorias['comida']}\n"
        detalles += f"• Bebidas: {categorias['bebida']}\n"
        detalles += f"• Postres: {categorias['postre']}\n"
        
        messagebox.showinfo("Detalles del Carrito", detalles)
    
    def vaciar_carrito(self):
        """Vaciar el carrito"""
        if not self.carrito:
            return
        
        if messagebox.askyesno("Vaciar carrito", 
                              "¿Estás seguro de vaciar todo el carrito?"):
            self.carrito = []
            self.actualizar_carrito()
            self.limpiar_totales()
            self.mostrar_notificacion("🗑️ Carrito vaciado")
    
    def limpiar_totales(self):
        """Limpiar los totales mostrados"""
        self.subtotal_var.set("$0")
        self.descuentos_var.set("$0")
        self.domicilio_var.set("$0")
        self.total_var.set("$0")
        self.promos_aplicadas = []
    
    def calcular_subtotal(self, carrito):
        """Calcular subtotal del carrito"""
        subtotal = 0
        for item in carrito:
            subtotal += item['precio'] * item['cantidad']
        return subtotal
    
    def contar_por_categoria(self, carrito, categoria):
        """Contar items por categoría"""
        count = 0
        for item in carrito:
            if item['categoria'] == categoria:
                count += item['cantidad']
        return count
    
    def aplicar_promos(self, carrito, subtotal, cupon, pago, hora):
        """Aplicar todas las promociones"""
        descuento_total = 0
        self.promos_aplicadas = []
        
        # Promo 1: "Combo bebida"
        if (self.contar_por_categoria(carrito, "comida") >= 2 and 
            self.contar_por_categoria(carrito, "bebida") >= 1):
            descuento = subtotal * 0.10
            descuento_total += descuento
            self.promos_aplicadas.append(f"COMBO BEBIDA: -${descuento:,.0f}")
        
        # Promo 2: "Postre más barato gratis"
        if subtotal >= 60000 and self.contar_por_categoria(carrito, "postre") >= 1:
            postre_mas_barato = float('inf')
            nombre_postre_barato = ""
            
            for item in carrito:
                if item['categoria'] == "postre":
                    if item['precio'] < postre_mas_barato:
                        postre_mas_barato = item['precio']
                        nombre_postre_barato = item['nombre']
            
            if postre_mas_barato != float('inf'):
                descuento_total += postre_mas_barato
                self.promos_aplicadas.append(f"POSTRE GRATIS: -${postre_mas_barato:,}")
        
        # Promo 3: Cupón "DOMI20"
        cupon_ingresado = cupon.strip().upper()
        if cupon_ingresado == "DOMI20":
            try:
                hora_str = hora
                if hora_str:
                    hora_num = int(hora_str.split(":")[0])
                    if 18 <= hora_num <= 21:
                        if "tarjeta" in pago.lower():
                            descuento = subtotal * 0.20
                            descuento_total += descuento
                            self.promos_aplicadas.append(f"CUPÓN DOMI20: -${descuento:,.0f}")
                        else:
                            self.promos_aplicadas.append("Cupón DOMI20 requiere tarjeta")
                    else:
                        self.promos_aplicadas.append("Cupón DOMI20 solo 18:00-21:00")
            except (ValueError, AttributeError):
                pass
        
        return descuento_total
    
    def calcular_domicilio(self, zona, subtotal):
        """Calcular costo de domicilio"""
        if subtotal >= 80000:
            self.promos_aplicadas.append("ENVÍO GRATIS: $0")
            return 0
        
        zona_nombre = zona.split(" - ")[0]
        for z in ZONAS:
            if z.startswith(zona_nombre):
                return ZONAS[z]
        return 0
    
    def calcular_total(self):
        """Calcular total final"""
        if not self.carrito:
            messagebox.showwarning("Carrito vacío", 
                                  "Agregue productos al carrito primero.")
            return
        
        # Verificar precios válidos
        for item in self.carrito:
            if item['precio'] <= 0:
                messagebox.showerror("ERROR", 
                                    f"Producto con precio inválido: {item['nombre']}")
                return
        
        subtotal = self.calcular_subtotal(self.carrito)
        descuentos = self.aplicar_promos(
            self.carrito, 
            subtotal,
            self.cupon_var.get(),
            self.pago_var.get(),
            self.hora_var.get()
        )
        
        domicilio = self.calcular_domicilio(self.zona_var.get(), subtotal)
        total = subtotal - descuentos + domicilio
        
        # Actualizar variables
        self.subtotal_var.set(f"${subtotal:,}")
        self.descuentos_var.set(f"-${descuentos:,}")
        self.domicilio_var.set(f"${domicilio:,}")
        self.total_var.set(f"${total:,}")
        
        self.mostrar_resumen_calculo(subtotal, descuentos, domicilio, total)
    
    def mostrar_resumen_calculo(self, subtotal, descuentos, domicilio, total):
        """Mostrar resumen del cálculo"""
        resumen = f"✅ CÁLCULO COMPLETADO\n"
        resumen += "=" * 35 + "\n\n"
        resumen += f"• Subtotal:    ${subtotal:>10,}\n"
        resumen += f"• Descuentos: -${descuentos:>9,}\n"
        resumen += f"• Domicilio:   ${domicilio:>10,}\n"
        resumen += f"• Total:       ${total:>10,}\n\n"
        
        if self.promos_aplicadas:
            resumen += "🎁 PROMOCIONES:\n"
            for promo in self.promos_aplicadas:
                resumen += f"  ✓ {promo}\n"
        
        messagebox.showinfo("Resumen del Cálculo", resumen)
    
    def generar_ticket(self):
        """Generar ticket de venta"""
        if not self.carrito:
            messagebox.showwarning("Carrito vacío", "No hay productos en el carrito.")
            return
        
        if self.total_var.get() == "$0":
            self.calcular_total()
        
        ticket_window = tk.Toplevel(self.root)
        ticket_window.title("🧾 TICKET - DOMIFLASH")
        ticket_window.geometry("500x600")
        
        # Frame principal
        main_frame = tk.Frame(ticket_window, padx=20, pady=20)
        main_frame.pack(fill="both", expand=True)
        
        # Encabezado
        tk.Label(main_frame, text="DOMIFLASH", 
                font=("Courier New", 20, "bold")).pack()
        tk.Label(main_frame, text="Ticket de Venta", 
                font=("Courier New", 12)).pack(pady=5)
        tk.Label(main_frame, text="="*40, 
                font=("Courier New", 10)).pack(pady=10)
        
        # Información
        info = f"""Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M')}
Zona: {self.zona_var.get().split(' - ')[0]}
Pago: {self.pago_var.get()}
"""
        tk.Label(main_frame, text=info, 
                font=("Courier New", 10), justify="left").pack(anchor="w", pady=10)
        
        # Productos
        tk.Label(main_frame, text="PRODUCTOS:", 
                font=("Courier New", 11, "bold")).pack(anchor="w", pady=5)
        
        for item in self.carrito:
            total_item = item['precio'] * item['cantidad']
            producto_text = f"{item['cantidad']}x {item['nombre'][:20]} ${total_item:,}"
            tk.Label(main_frame, text=producto_text, 
                    font=("Courier New", 9)).pack(anchor="w")
        
        tk.Label(main_frame, text="-"*40, 
                font=("Courier New", 10)).pack(pady=10)
        
        # Totales
        totales_text = f"""Subtotal:   ${self.subtotal_var.get()[1:]}
Descuentos: -${self.descuentos_var.get()[2:]}
Domicilio:  ${self.domicilio_var.get()[1:]}
{"="*40}
TOTAL:      ${self.total_var.get()[1:]}
"""
        tk.Label(main_frame, text=totales_text, 
                font=("Courier New", 10)).pack(anchor="w")
        
        # Botón cerrar
        tk.Button(main_frame, text="CERRAR", 
                 command=ticket_window.destroy).pack(pady=20)
    
    def finalizar_compra(self):
        """Finalizar la compra"""
        if not self.carrito:
            messagebox.showwarning("Carrito vacío", "No hay productos en el carrito.")
            return
        
        if self.total_var.get() == "$0":
            self.calcular_total()
        
        total_text = self.total_var.get()
        
        confirmacion = messagebox.askyesno("CONFIRMAR COMPRA", 
                                          f"TOTAL: {total_text}\n\n"
                                          f"¿Finalizar compra?")
        
        if confirmacion:
            messagebox.showinfo("¡COMPRA EXITOSA!", 
                              f"Pedido confirmado por {total_text}\n\n"
                              f"Tiempo estimado: 35-50 minutos\n"
                              f"¡Gracias por elegir DomiFlash!")
            
            self.generar_ticket()
            
            # Reiniciar
            self.carrito = []
            self.actualizar_carrito()
            self.limpiar_totales()
            self.cupon_var.set("")

def main():
    """Función principal"""
    root = tk.Tk()
    
    # Intentar configurar icono
    try:
        root.iconbitmap(default='')
    except:
        pass
    
    app = DomiFlashApp(root)
    root.mainloop()

if __name__ == "__main__":
    print("=" * 60)
    print("🚀 FAST FOOD POS - DOMIFLASH")
    print("=" * 60)
    print("\nCARACTERÍSTICAS:")
    print("1. ✅ 14 productos con imágenes/emojis")
    print("2. ✅ Sistema de carrito completo")
    print("3. ✅ 4 promociones implementadas")
    print("4. ✅ Interfaz responsiva y ajustable")
    print("5. ✅ Ticket de venta")
    print("\nREQUISITO: pip install pillow (opcional para imágenes)")
    print("=" * 60)
    
    main()