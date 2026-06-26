import math
import random
import tkinter as tk
from typing import NamedTuple


class Question(NamedTuple):
    q: str
    choices: list[str]
    answer: int


PLAYER = "X"
AI = "O"
EMPTY = ""
WINNING_LINES = (
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
)

WIDTH =1000
HEIGHT = 2000
GROUND_Y = 350
PLAYER_SIZE = 32
GRAVITY = 1
JUMP_VELOCITY = -16
SNAKE_CELL = 20
SNAKE_COLS = 28
SNAKE_ROWS = 18


class ArcadeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Mini Game Arcade")
        self.root.resizable(False, False)
        self.root.configure(bg="#0f172a")
        self.active_frame = None
        self.show_menu()

    def clear_screen(self):
        if self.active_frame is not None:
            if hasattr(self.active_frame, "stop"):
                self.active_frame.stop()
            self.active_frame.destroy()
        self.active_frame = None

    def show_menu(self):
        self.clear_screen()
        frame = tk.Frame(self.root, bg="#0f172a")
        frame.pack(fill="both", expand=True)
        self.active_frame = frame

        tk.Label(
            frame,
            text="Mini Game Arcade",
            font=("Segoe UI", 30, "bold"),
            fg="#f8fafc",
            bg="#0f172a",
        ).pack(pady=(24, 8))

        tk.Label(
            frame,
            text="Pick a game",
            font=("Segoe UI", 13, "bold"),
            fg="#cbd5e1",
            bg="#0f172a",
        ).pack(pady=(0, 12))

        # Scrollable area for menu buttons
        container = tk.Frame(frame, bg="#0f172a")
        container.pack(fill="both", expand=True, padx=8, pady=(0, 12))

        canvas = tk.Canvas(container, bg="#0f172a", highlightthickness=0)
        scrollbar = tk.Scrollbar(container, orient="vertical", command=canvas.yview)
        scroll_frame = tk.Frame(canvas, bg="#0f172a")

        scroll_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Mouse wheel support (bind only while pointer is over the menu)
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

        canvas.bind("<Enter>", lambda e: canvas.bind_all("<MouseWheel>", _on_mousewheel))
        canvas.bind("<Leave>", lambda e: canvas.unbind_all("<MouseWheel>"))

        # Menu buttons live inside scroll_frame so the list can scroll
        self.menu_button(
            scroll_frame,
            "Tic Tac Toe vs AI",
            "Play Xs and Os with easy, medium, or hard AI.",
            "#2563eb",
            self.show_tic_tac_toe,
        ).pack(fill="x", padx=44, pady=8)

        self.menu_button(
            scroll_frame,
            "Obby Runner",
            "Jump over blocks, grab coins, and survive longer.",
            "#16a34a",
            self.show_obby,
        ).pack(fill="x", padx=44, pady=8)

        self.menu_button(
            scroll_frame,
            "Snake Rush",
            "Use the arrow keys, eat food, and avoid crashing.",
            "#db2777",
            self.show_snake,
        ).pack(fill="x", padx=44, pady=8)

        self.menu_button(
            scroll_frame,
            "Whack-a-Target",
            "Click targets fast before the countdown ends.",
            "#ea580c",
            self.show_whack_target,
        ).pack(fill="x", padx=44, pady=8)

        self.menu_button(
            scroll_frame,
            "Quis - Israel Quiz",
            "Answer multiple-choice questions about Israel.",
            "#8b5cf6",
            self.show_quis,
        ).pack(fill="x", padx=44, pady=8)

        self.menu_button(
            scroll_frame,
            "Sky Shooter",
            "Fly and shoot falling rocks. Press M for a mega blast.",
            "#0891b2",
            self.show_sky_shooter,
        ).pack(fill="x", padx=44, pady=8)

        self.menu_button(
            scroll_frame,
            "Solitaire",
            "Classic Klondike solitaire. Click to select, click to move.",
            "#7c3aed",
            self.show_solitaire,
        ).pack(fill="x", padx=44, pady=8)

        self.menu_button(
            scroll_frame,
            "Brick Breaker",
            "Bounce the ball, smash all bricks, survive 3 lives.",
            "#b45309",
            self.show_brick_breaker,
        ).pack(fill="x", padx=44, pady=8)

        self.menu_button(
            scroll_frame,
            "Blackjack",
            "Beat the dealer to 21. Hit, stand, or double down.",
            "#059669",
            self.show_blackjack,
        ).pack(fill="x", padx=44, pady=8)

    def menu_button(self, parent, title, subtitle, color, command):
        # Create a framed, clickable menu row with a colored accent bar, title and subtitle
        frame = tk.Frame(parent, bg="#0f172a")
        accent = tk.Frame(frame, width=8, bg=color)
        accent.pack(side="left", fill="y", padx=(0, 12), pady=6)

        content = tk.Frame(frame, bg="#0f172a")
        content.pack(side="left", fill="x", expand=True)

        title_lbl = tk.Label(
            content,
            text=title,
            font=("Segoe UI", 14, "bold"),
            fg="#f8fafc",
            bg="#0f172a",
            anchor="w",
        )
        title_lbl.pack(fill="x")

        subtitle_lbl = tk.Label(
            content,
            text=subtitle,
            font=("Segoe UI", 10),
            fg="#cbd5e1",
            bg="#0f172a",
            anchor="w",
        )
        subtitle_lbl.pack(fill="x", pady=(2, 6))

        arrow = tk.Label(frame, text="▶", font=("Segoe UI", 12, "bold"), fg="#94a3b8", bg="#0f172a")
        arrow.pack(side="right", padx=(6, 44))

        # Hover effects
        def on_enter(e):
            frame.config(bg="#071025")
            content.config(bg="#071025")
            title_lbl.config(bg="#071025")
            subtitle_lbl.config(bg="#071025")
            arrow.config(bg="#071025")
            frame.config(cursor="hand2")

        def on_leave(e):
            frame.config(bg="#0f172a")
            content.config(bg="#0f172a")
            title_lbl.config(bg="#0f172a")
            subtitle_lbl.config(bg="#0f172a")
            arrow.config(bg="#0f172a")
            frame.config(cursor="")

        # Click anywhere on the row to activate
        def on_click(e=None):
            try:
                command()
            except Exception:
                pass

        for widget in (frame, content, title_lbl, subtitle_lbl, arrow, accent):
            widget.bind("<Enter>", on_enter)
            widget.bind("<Leave>", on_leave)
            widget.bind("<Button-1>", on_click)

        return frame

    def show_tic_tac_toe(self):
        self.clear_screen()
        self.active_frame = TicTacToeAI(self.root, self.show_menu)
        self.active_frame.pack(fill="both", expand=True)

    def show_obby(self):
        self.clear_screen()
        self.active_frame = ObbyRunner(self.root, self.show_menu)
        self.active_frame.pack(fill="both", expand=True)

    def show_snake(self):
        self.clear_screen()
        self.active_frame = SnakeRush(self.root, self.show_menu)
        self.active_frame.pack(fill="both", expand=True)

    def show_whack_target(self):
        self.clear_screen()
        self.active_frame = WhackTarget(self.root, self.show_menu)
        self.active_frame.pack(fill="both", expand=True)

    def show_quis(self):
        self.clear_screen()
        self.active_frame = Quis(self.root, self.show_menu)
        self.active_frame.pack(fill="both", expand=True)

    def show_sky_shooter(self):
        self.clear_screen()
        self.active_frame = SkyShooter(self.root, self.show_menu)
        self.active_frame.pack(fill="both", expand=True)

    def show_solitaire(self):
        self.clear_screen()
        self.active_frame = Solitaire(self.root, self.show_menu)
        self.active_frame.pack(fill="both", expand=True)

    def show_brick_breaker(self):
        self.clear_screen()
        self.active_frame = BrickBreaker(self.root, self.show_menu)
        self.active_frame.pack(fill="both", expand=True)

    def show_blackjack(self):
        self.clear_screen()
        self.active_frame = Blackjack(self.root, self.show_menu)
        self.active_frame.pack(fill="both", expand=True)


class TicTacToeAI(tk.Frame):
    def __init__(self, root, back_command):
        super().__init__(root, bg="#111827")
        self.back_command = back_command
        self.board = [EMPTY] * 9
        self.game_over = False
        self.ai_starts_next = False
        self.scores = {"player": 0, "ai": 0, "draws": 0}
        self.difficulty = tk.StringVar(value="Hard")

        top_bar = tk.Frame(self, bg="#111827")
        top_bar.grid(row=0, column=0, columnspan=3, sticky="ew", padx=5, pady=(5, 0))
        tk.Button(
            top_bar,
            text="Back",
            font=("Segoe UI", 10, "bold"),
            fg="#f9fafb",
            bg="#374151",
            activebackground="#4b5563",
            relief="flat",
            command=self.back_command,
        ).pack(side="left")

        self.status = tk.Label(
            self,
            text="Your turn",
            font=("Segoe UI", 18, "bold"),
            fg="#f9fafb",
            bg="#111827",
            padx=12,
            pady=8,
        )
        self.status.grid(row=1, column=0, columnspan=3, sticky="ew")

        self.score_label = tk.Label(
            self,
            text=self.score_text(),
            font=("Segoe UI", 11, "bold"),
            fg="#cbd5e1",
            bg="#111827",
            pady=4,
        )
        self.score_label.grid(row=2, column=0, columnspan=3, sticky="ew")

        self.buttons = []
        for index in range(9):
            button = tk.Button(
                self,
                text="",
                font=("Segoe UI", 36, "bold"),
                width=4,
                height=2,
                bg="#1f2937",
                fg="#f9fafb",
                activebackground="#374151",
                activeforeground="#f9fafb",
                relief="flat",
                bd=0,
                command=lambda square=index: self.player_move(square),
            )
            button.grid(row=(index // 3) + 3, column=index % 3, padx=5, pady=5)
            self.buttons.append(button)

        for column in range(3):
            self.grid_columnconfigure(column, weight=1)

        controls = tk.Frame(self, bg="#111827")
        controls.grid(row=6, column=0, columnspan=3, sticky="ew", padx=5, pady=(8, 5))

        tk.Label(
            controls,
            text="Difficulty",
            font=("Segoe UI", 10, "bold"),
            fg="#cbd5e1",
            bg="#111827",
        ).pack(side="left", padx=(0, 6))

        for mode in ("Easy", "Medium", "Hard"):
            tk.Radiobutton(
                controls,
                text=mode,
                value=mode,
                variable=self.difficulty,
                indicatoron=False,
                width=8,
                font=("Segoe UI", 10, "bold"),
                fg="#f9fafb",
                bg="#334155",
                selectcolor="#2563eb",
                activebackground="#475569",
                activeforeground="#f9fafb",
                relief="flat",
                command=self.restart_round,
            ).pack(side="left", padx=2)

        tk.Button(
            self,
            text="New Round",
            font=("Segoe UI", 12, "bold"),
            fg="#111827",
            bg="#facc15",
            activebackground="#fde047",
            relief="flat",
            command=self.restart_round,
        ).grid(row=7, column=0, columnspan=3, sticky="ew", padx=5, pady=(2, 5))

        tk.Button(
            self,
            text="Reset Score",
            font=("Segoe UI", 11, "bold"),
            fg="#f9fafb",
            bg="#374151",
            activebackground="#4b5563",
            relief="flat",
            command=self.reset_score,
        ).grid(row=8, column=0, columnspan=3, sticky="ew", padx=5, pady=(0, 6))

    def player_move(self, square):
        if self.game_over or self.board[square] != EMPTY:
            return
        self.set_square(square, PLAYER)
        if self.finish_turn():
            return
        self.status.config(text="AI thinking...")
        self.disable_empty_buttons()
        self.after(350, self.ai_move)

    def ai_move(self):
        if self.game_over:
            return
        square = self.choose_ai_move()
        if square is not None:
            self.set_square(square, AI)
        if not self.finish_turn():
            self.status.config(text="Your turn")
            self.enable_empty_buttons()

    def choose_ai_move(self):
        open_squares = self.open_squares(self.board)
        if not open_squares:
            return None
        mode = self.difficulty.get()
        if mode == "Easy":
            return random.choice(open_squares)
        if mode == "Medium" and random.random() < 0.45:
            return self.find_tactical_move() or random.choice(open_squares)
        return self.find_best_move()

    def find_tactical_move(self):
        for mark in (AI, PLAYER):
            for square in self.open_squares(self.board):
                self.board[square] = mark
                winner = self.get_winner(self.board)[0]
                self.board[square] = EMPTY
                if winner == mark:
                    return square
        return None

    def set_square(self, square, mark):
        self.board[square] = mark
        color = "#38bdf8" if mark == PLAYER else "#fb7185"
        self.buttons[square].config(
            text=mark,
            fg=color,
            disabledforeground=color,
            state="disabled",
            bg="#263244",
        )

    def finish_turn(self):
        winner, line = self.get_winner(self.board)
        if winner:
            self.game_over = True
            if winner == PLAYER:
                self.scores["player"] += 1
                self.status.config(text="You win the round")
            else:
                self.scores["ai"] += 1
                self.status.config(text="AI wins the round")
            self.highlight_line(line)
            self.score_label.config(text=self.score_text())
            return True

        if EMPTY not in self.board:
            self.game_over = True
            self.scores["draws"] += 1
            self.status.config(text="Draw round")
            self.score_label.config(text=self.score_text())
            for button in self.buttons:
                button.config(bg="#334155")
            return True
        return False

    def find_best_move(self):
        best_score = -10
        best_square = None
        for square in self.open_squares(self.board):
            self.board[square] = AI
            score = self.minimax(self.board, is_ai_turn=False)
            self.board[square] = EMPTY
            if score > best_score:
                best_score = score
                best_square = square
        return best_square

    def minimax(self, board, is_ai_turn):
        winner = self.get_winner(board)[0]
        if winner == AI:
            return 1
        if winner == PLAYER:
            return -1
        if EMPTY not in board:
            return 0
        if is_ai_turn:
            best_score = -10
            for square in self.open_squares(board):
                board[square] = AI
                best_score = max(best_score, self.minimax(board, is_ai_turn=False))
                board[square] = EMPTY
            return best_score
        best_score = 10
        for square in self.open_squares(board):
            board[square] = PLAYER
            best_score = min(best_score, self.minimax(board, is_ai_turn=True))
            board[square] = EMPTY
        return best_score

    def open_squares(self, board):
        return [index for index, mark in enumerate(board) if mark == EMPTY]

    def get_winner(self, board):
        for line in WINNING_LINES:
            first, second, third = line
            if board[first] and board[first] == board[second] == board[third]:
                return board[first], line
        return None, None

    def highlight_line(self, line):
        for square in line:
            self.buttons[square].config(bg="#14532d")
        for index, button in enumerate(self.buttons):
            if index not in line:
                button.config(bg="#334155")

    def disable_empty_buttons(self):
        for index, button in enumerate(self.buttons):
            if self.board[index] == EMPTY:
                button.config(state="disabled")

    def enable_empty_buttons(self):
        for index, button in enumerate(self.buttons):
            if self.board[index] == EMPTY:
                button.config(state="normal")

    def restart_round(self):
        self.ai_starts_next = not self.ai_starts_next
        self.board = [EMPTY] * 9
        self.game_over = False
        for button in self.buttons:
            button.config(text="", state="normal", bg="#1f2937")
        if self.ai_starts_next:
            self.status.config(text="AI starts")
            self.disable_empty_buttons()
            self.after(350, self.ai_move)
        else:
            self.status.config(text="Your turn")

    def reset_score(self):
        self.scores = {"player": 0, "ai": 0, "draws": 0}
        self.score_label.config(text=self.score_text())
        self.restart_round()

    def score_text(self):
        return f"You {self.scores['player']}   AI {self.scores['ai']}   Draws {self.scores['draws']}"


class ObbyRunner(tk.Frame):
    def __init__(self, root, back_command):
        super().__init__(root, bg="#0f172a")
        self.back_command = back_command
        self.running = True
        self.started = False
        self.game_over = False
        self.score = 0
        self.best = 0
        self.coins_collected = 0
        self.player_y = GROUND_Y - PLAYER_SIZE
        self.player_vy = 0
        self.on_ground = True
        self.obstacles = []
        self.coins = []
        self.spawn_timer = 0
        self.coin_timer = 0

        top_bar = tk.Frame(self, bg="#0f172a")
        top_bar.pack(fill="x", padx=8, pady=8)
        tk.Button(
            top_bar,
            text="Back",
            font=("Segoe UI", 10, "bold"),
            fg="#f9fafb",
            bg="#374151",
            activebackground="#4b5563",
            relief="flat",
            command=self.back_command,
        ).pack(side="left")
        tk.Label(
            top_bar,
            text="Space / Click to jump",
            font=("Segoe UI", 11, "bold"),
            fg="#cbd5e1",
            bg="#0f172a",
        ).pack(side="right")

        self.canvas = tk.Canvas(self, width=WIDTH, height=HEIGHT, bg="#172554", highlightthickness=0)
        self.canvas.pack(padx=8, pady=(0, 8))
        self.root = root
        self.root.bind("<space>", self.jump)
        self.canvas.bind("<Button-1>", self.jump)

        self.score_text = self.canvas.create_text(
            14, 14, anchor="nw", fill="#f8fafc", font=("Segoe UI", 15, "bold"), text="Score: 0"
        )
        self.best_text = self.canvas.create_text(
            14, 40, anchor="nw", fill="#cbd5e1", font=("Segoe UI", 11, "bold"), text="Best: 0"
        )
        self.message_text = self.canvas.create_text(
            WIDTH // 2,
            HEIGHT // 2,
            fill="#f8fafc",
            font=("Segoe UI", 20, "bold"),
            text="Click or press Space to start",
        )
        self.ground = self.canvas.create_rectangle(0, GROUND_Y, WIDTH, HEIGHT, fill="#166534", outline="")
        self.ground_top = self.canvas.create_rectangle(0, GROUND_Y - 8, WIDTH, GROUND_Y, fill="#22c55e", outline="")
        self.player = self.canvas.create_rectangle(
            84,
            self.player_y,
            84 + PLAYER_SIZE,
            self.player_y + PLAYER_SIZE,
            fill="#facc15",
            outline="",
        )
        self.update()

    def stop(self):
        self.running = False
        self.root.unbind("<space>")

    def jump(self, event=None):
        if self.game_over:
            self.restart()
            return
        if not self.started:
            self.started = True
            self.canvas.itemconfigure(self.message_text, text="")
        if self.on_ground:
            self.player_vy = JUMP_VELOCITY
            self.on_ground = False

    def restart(self):
        for obstacle in self.obstacles:
            self.canvas.delete(obstacle["id"])
        for coin in self.coins:
            self.canvas.delete(coin["id"])
        self.obstacles.clear()
        self.coins.clear()
        self.score = 0
        self.coins_collected = 0
        self.player_y = GROUND_Y - PLAYER_SIZE
        self.player_vy = 0
        self.on_ground = True
        self.started = False
        self.game_over = False
        self.spawn_timer = 0
        self.coin_timer = 0
        self.canvas.coords(self.player, 84, self.player_y, 84 + PLAYER_SIZE, self.player_y + PLAYER_SIZE)
        self.canvas.itemconfigure(self.message_text, text="Click or press Space to start")
        self.canvas.itemconfigure(self.score_text, text="Score: 0")
        self.canvas.itemconfigure(self.best_text, text=f"Best: {self.best}")

    def spawn_obstacle(self):
        width = random.choice((26, 34, 44))
        height = random.randint(34, 76)
        obstacle = self.canvas.create_rectangle(
            WIDTH + 20,
            GROUND_Y - height,
            WIDTH + 20 + width,
            GROUND_Y,
            fill="#ef4444",
            outline="",
        )
        self.obstacles.append({"id": obstacle, "x": WIDTH + 20, "w": width, "h": height})

    def spawn_coin(self):
        y = random.randint(GROUND_Y - 150, GROUND_Y - 82)
        coin = self.canvas.create_oval(WIDTH + 20, y, WIDTH + 38, y + 18, fill="#fde047", outline="")
        self.coins.append({"id": coin, "x": WIDTH + 20, "y": y, "w": 18, "h": 18})

    def update(self):
        if not self.running:
            return
        if self.started and not self.game_over:
            self.score += 1
            speed = min(13, 6 + self.score // 420)
            self.spawn_timer += 1
            self.coin_timer += 1

            if self.spawn_timer > max(34, 78 - self.score // 45):
                self.spawn_timer = 0
                self.spawn_obstacle()
            if self.coin_timer > 90:
                self.coin_timer = 0
                self.spawn_coin()

            self.player_vy += GRAVITY
            self.player_y += self.player_vy
            if self.player_y >= GROUND_Y - PLAYER_SIZE:
                self.player_y = GROUND_Y - PLAYER_SIZE
                self.player_vy = 0
                self.on_ground = True
            self.canvas.coords(self.player, 84, self.player_y, 84 + PLAYER_SIZE, self.player_y + PLAYER_SIZE)

            self.move_obstacles(speed)
            self.move_coins(speed)
            self.canvas.itemconfigure(
                self.score_text,
                text=f"Score: {self.score}   Coins: {self.coins_collected}",
            )
            self.canvas.itemconfigure(self.best_text, text=f"Best: {max(self.best, self.score)}")

        self.after(20, self.update)

    def move_obstacles(self, speed):
        player_box = self.canvas.coords(self.player)
        remaining = []
        for obstacle in self.obstacles:
            obstacle["x"] -= speed
            self.canvas.coords(
                obstacle["id"],
                obstacle["x"],
                GROUND_Y - obstacle["h"],
                obstacle["x"] + obstacle["w"],
                GROUND_Y,
            )
            obstacle_box = self.canvas.coords(obstacle["id"])
            if self.overlaps(player_box, obstacle_box):
                self.end_game()
                return
            if obstacle["x"] + obstacle["w"] > 0:
                remaining.append(obstacle)
            else:
                self.canvas.delete(obstacle["id"])
        self.obstacles = remaining

    def move_coins(self, speed):
        player_box = self.canvas.coords(self.player)
        remaining = []
        for coin in self.coins:
            coin["x"] -= speed
            self.canvas.coords(coin["id"], coin["x"], coin["y"], coin["x"] + coin["w"], coin["y"] + coin["h"])
            coin_box = self.canvas.coords(coin["id"])
            if self.overlaps(player_box, coin_box):
                self.score += 50
                self.coins_collected += 1
                self.canvas.delete(coin["id"])
            elif coin["x"] + coin["w"] > 0:
                remaining.append(coin)
            else:
                self.canvas.delete(coin["id"])
        self.coins = remaining

    def overlaps(self, first, second):
        return first[0] < second[2] and first[2] > second[0] and first[1] < second[3] and first[3] > second[1]

    def end_game(self):
        self.game_over = True
        self.best = max(self.best, self.score)
        self.canvas.itemconfigure(
            self.message_text,
            text=f"Game over - Score {self.score}\nPress Space or click to retry",
        )


class SnakeRush(tk.Frame):
    def __init__(self, root, back_command):
        super().__init__(root, bg="#111827")
        self.root = root
        self.back_command = back_command
        self.running = True
        self.started = False
        self.paused = False
        self.game_over = False
        self.score = 0
        self.best = 0
        self.direction = (1, 0)
        self.next_direction = (1, 0)
        self.snake = []
        self.food = None
        self.bonus_food = None
        self.bonus_timer = 0
        self.obstacles = []

        top_bar = tk.Frame(self, bg="#111827")
        top_bar.pack(fill="x", padx=8, pady=8)
        tk.Button(
            top_bar,
            text="Back",
            font=("Segoe UI", 10, "bold"),
            fg="#f9fafb",
            bg="#374151",
            activebackground="#4b5563",
            relief="flat",
            command=self.back_command,
        ).pack(side="left")
        tk.Label(
            top_bar,
            text="Arrow keys to move - P to pause",
            font=("Segoe UI", 11, "bold"),
            fg="#cbd5e1",
            bg="#111827",
        ).pack(side="right")

        canvas_width = SNAKE_COLS * SNAKE_CELL
        canvas_height = SNAKE_ROWS * SNAKE_CELL
        self.canvas = tk.Canvas(self, width=canvas_width, height=canvas_height, bg="#020617", highlightthickness=0)
        self.canvas.pack(padx=8, pady=(0, 8))

        self.root.bind("<Up>", lambda event: self.turn(0, -1))
        self.root.bind("<Down>", lambda event: self.turn(0, 1))
        self.root.bind("<Left>", lambda event: self.turn(-1, 0))
        self.root.bind("<Right>", lambda event: self.turn(1, 0))
        self.root.bind("<space>", self.start_or_retry)
        self.root.bind("<KeyPress-p>", self.toggle_pause)
        self.root.bind("<KeyPress-P>", self.toggle_pause)
        self.canvas.bind("<Button-1>", self.start_or_retry)

        self.score_text = self.canvas.create_text(
            12, 10, anchor="nw", fill="#f8fafc", font=("Segoe UI", 14, "bold"), text="Score: 0"
        )
        self.best_text = self.canvas.create_text(
            12, 34, anchor="nw", fill="#cbd5e1", font=("Segoe UI", 10, "bold"), text="Best: 0"
        )
        self.level_text = self.canvas.create_text(
            12, 54, anchor="nw", fill="#fbbf24", font=("Segoe UI", 10, "bold"), text="Level: 1"
        )
        self.message_text = self.canvas.create_text(
            canvas_width // 2,
            canvas_height // 2,
            fill="#f8fafc",
            font=("Segoe UI", 18, "bold"),
            text="Press Space or click to start",
            justify="center",
        )
        self.reset_round()
        self.tick()

    def stop(self):
        self.running = False
        for key in ("<Up>", "<Down>", "<Left>", "<Right>", "<space>", "<KeyPress-p>", "<KeyPress-P>"):
            self.root.unbind(key)

    def reset_round(self):
        center_x = SNAKE_COLS // 2
        center_y = SNAKE_ROWS // 2
        self.snake = [(center_x, center_y), (center_x - 1, center_y), (center_x - 2, center_y)]
        self.direction = (1, 0)
        self.next_direction = (1, 0)
        self.score = 0
        self.started = False
        self.paused = False
        self.game_over = False
        self.bonus_food = None
        self.bonus_timer = 0
        self.obstacles = self.make_obstacles()
        self.food = self.new_food()
        self.draw()
        self.canvas.itemconfigure(self.message_text, text="Press Space or click to start\nWrap through walls")

    def start_or_retry(self, event=None):
        if self.game_over:
            self.reset_round()
            return
        if not self.started:
            self.started = True
            self.canvas.itemconfigure(self.message_text, text="")

    def toggle_pause(self, event=None):
        if not self.started or self.game_over:
            return
        self.paused = not self.paused
        text = "Paused\nPress P to resume" if self.paused else ""
        self.canvas.itemconfigure(self.message_text, text=text)

    def turn(self, dx, dy):
        if self.game_over:
            return
        current_dx, current_dy = self.direction
        if (dx, dy) == (-current_dx, -current_dy):
            return
        self.next_direction = (dx, dy)
        if not self.started:
            self.started = True
            self.canvas.itemconfigure(self.message_text, text="")

    def tick(self):
        if not self.running:
            return
        if self.started and not self.paused and not self.game_over:
            self.move()
        delay = max(120, 220 - self.score * 3)
        self.after(delay, self.tick)

    def move(self):
        self.direction = self.next_direction
        head_x, head_y = self.snake[0]
        dx, dy = self.direction
        new_head = ((head_x + dx) % SNAKE_COLS, (head_y + dy) % SNAKE_ROWS)

        hit_self = new_head in self.snake
        hit_obstacle = new_head in self.obstacles
        if hit_self or hit_obstacle:
            self.end_game()
            return

        self.snake.insert(0, new_head)
        if new_head == self.food:
            self.score += 1
            self.best = max(self.best, self.score)
            self.obstacles = self.make_obstacles()
            self.food = self.new_food()
            self.maybe_spawn_bonus()
        elif self.bonus_food and new_head == self.bonus_food:
            self.score += 3
            self.best = max(self.best, self.score)
            self.bonus_food = None
            self.bonus_timer = 0
            self.obstacles = self.make_obstacles()
            self.snake.extend([self.snake[-1]] * 2)
        else:
            self.snake.pop()
            if self.bonus_food:
                self.bonus_timer -= 1
                if self.bonus_timer <= 0:
                    self.bonus_food = None
        self.draw()

    def new_food(self):
        open_cells = [
            (col, row)
            for col in range(SNAKE_COLS)
            for row in range(SNAKE_ROWS)
            if (
                (col, row) not in self.snake
                and (col, row) not in self.obstacles
                and (col, row) != self.food
                and (col, row) != self.bonus_food
            )
        ]
        return random.choice(open_cells)

    def make_obstacles(self):
        obstacle_count = min(12, self.score // 4)
        blocked = set(self.snake)
        if self.food:
            blocked.add(self.food)
        if self.bonus_food:
            blocked.add(self.bonus_food)
        obstacles = set()
        while len(obstacles) < obstacle_count:
            cell = (random.randrange(2, SNAKE_COLS - 2), random.randrange(3, SNAKE_ROWS - 2))
            if cell not in blocked:
                obstacles.add(cell)
        return obstacles

    def maybe_spawn_bonus(self):
        if self.score and self.score % 5 == 0:
            self.bonus_food = self.new_food()
            self.bonus_timer = 28

    def draw(self):
        self.canvas.delete("snake")
        self.canvas.delete("food")
        self.canvas.delete("bonus")
        self.canvas.delete("obstacle")
        for col, row in self.obstacles:
            x1 = col * SNAKE_CELL
            y1 = row * SNAKE_CELL
            x2 = x1 + SNAKE_CELL - 2
            y2 = y1 + SNAKE_CELL - 2
            self.canvas.create_rectangle(x1, y1, x2, y2, fill="#64748b", outline="", tags="obstacle")

        for index, (col, row) in enumerate(self.snake):
            x1 = col * SNAKE_CELL
            y1 = row * SNAKE_CELL
            x2 = x1 + SNAKE_CELL - 2
            y2 = y1 + SNAKE_CELL - 2
            color = "#22c55e" if index == 0 else "#16a34a"
            self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="", tags="snake")

        food_x, food_y = self.food
        x1 = food_x * SNAKE_CELL + 3
        y1 = food_y * SNAKE_CELL + 3
        x2 = x1 + SNAKE_CELL - 6
        y2 = y1 + SNAKE_CELL - 6
        self.canvas.create_oval(x1, y1, x2, y2, fill="#fb7185", outline="", tags="food")
        if self.bonus_food:
            bonus_x, bonus_y = self.bonus_food
            x1 = bonus_x * SNAKE_CELL + 2
            y1 = bonus_y * SNAKE_CELL + 2
            x2 = x1 + SNAKE_CELL - 4
            y2 = y1 + SNAKE_CELL - 4
            self.canvas.create_oval(x1, y1, x2, y2, fill="#facc15", outline="", tags="bonus")

        self.canvas.itemconfigure(self.score_text, text=f"Score: {self.score}")
        self.canvas.itemconfigure(self.best_text, text=f"Best: {self.best}")
        self.canvas.itemconfigure(self.level_text, text=f"Level: {1 + self.score // 5}")
        self.canvas.tag_raise(self.score_text)
        self.canvas.tag_raise(self.best_text)
        self.canvas.tag_raise(self.level_text)
        self.canvas.tag_raise(self.message_text)

    def end_game(self):
        self.game_over = True
        self.canvas.itemconfigure(
            self.message_text,
            text=f"Game over - Score {self.score}\nPress Space or click to retry",
        )


class WhackTarget(tk.Frame):
    def __init__(self, root, back_command):
        super().__init__(root, bg="#111827")
        self.root = root
        self.back_command = back_command
        self.running = True
        self.started = False
        self.game_over = False
        self.score = 0
        self.best = 0
        self.time_left = 30
        self.target_id = None
        self.target_radius = 34
        self.target_center = (0, 0)

        top_bar = tk.Frame(self, bg="#111827")
        top_bar.pack(fill="x", padx=8, pady=8)
        tk.Button(
            top_bar,
            text="Back",
            font=("Segoe UI", 10, "bold"),
            fg="#f9fafb",
            bg="#374151",
            activebackground="#4b5563",
            relief="flat",
            command=self.back_command,
        ).pack(side="left")
        tk.Label(
            top_bar,
            text="Click targets - avoid missing",
            font=("Segoe UI", 11, "bold"),
            fg="#cbd5e1",
            bg="#111827",
        ).pack(side="right")

        self.canvas = tk.Canvas(self, width=620, height=420, bg="#1e1b4b", highlightthickness=0)
        self.canvas.pack(padx=8, pady=(0, 8))
        self.canvas.bind("<Button-1>", self.click)
        self.root.bind("<space>", self.start_or_retry)

        self.score_text = self.canvas.create_text(
            14, 12, anchor="nw", fill="#f8fafc", font=("Segoe UI", 15, "bold"), text="Score: 0"
        )
        self.timer_text = self.canvas.create_text(
            14, 40, anchor="nw", fill="#fbbf24", font=("Segoe UI", 12, "bold"), text="Time: 30"
        )
        self.best_text = self.canvas.create_text(
            14, 64, anchor="nw", fill="#cbd5e1", font=("Segoe UI", 10, "bold"), text="Best: 0"
        )
        self.message_text = self.canvas.create_text(
            310,
            210,
            fill="#f8fafc",
            font=("Segoe UI", 19, "bold"),
            text="Press Space or click to start",
            justify="center",
        )

    def stop(self):
        self.running = False
        self.root.unbind("<space>")

    def start_or_retry(self, event=None):
        if self.started and not self.game_over:
            return
        self.started = True
        self.game_over = False
        self.score = 0
        self.time_left = 30
        self.target_radius = 34
        self.canvas.itemconfigure(self.message_text, text="")
        self.update_labels()
        self.spawn_target()
        self.countdown()

    def click(self, event):
        if not self.started or self.game_over:
            self.start_or_retry()
            return

        center_x, center_y = self.target_center
        distance = ((event.x - center_x) ** 2 + (event.y - center_y) ** 2) ** 0.5
        if distance <= self.target_radius:
            self.score += 1
            self.target_radius = max(14, 34 - self.score // 3)
            self.spawn_target()
        else:
            self.score = max(0, self.score - 1)
            self.flash_miss(event.x, event.y)
        self.best = max(self.best, self.score)
        self.update_labels()

    def spawn_target(self):
        if self.target_id is not None:
            self.canvas.delete(self.target_id)
        margin = self.target_radius + 18
        x = random.randint(margin, 620 - margin)
        y = random.randint(margin + 62, 420 - margin)
        self.target_center = (x, y)
        color = random.choice(("#fb7185", "#38bdf8", "#facc15", "#4ade80"))
        self.target_id = self.canvas.create_oval(
            x - self.target_radius,
            y - self.target_radius,
            x + self.target_radius,
            y + self.target_radius,
            fill=color,
            outline="#f8fafc",
            width=3,
        )
        self.canvas.tag_lower(self.target_id, self.score_text)

    def flash_miss(self, x, y):
        marker = self.canvas.create_text(x, y, text="-1", fill="#fca5a5", font=("Segoe UI", 14, "bold"))
        self.after(300, lambda: self.canvas.delete(marker))

    def countdown(self):
        if not self.running or not self.started or self.game_over:
            return
        self.time_left -= 1
        self.update_labels()
        if self.time_left <= 0:
            self.end_game()
            return
        self.after(1000, self.countdown)

    def update_labels(self):
        self.canvas.itemconfigure(self.score_text, text=f"Score: {self.score}")
        self.canvas.itemconfigure(self.timer_text, text=f"Time: {self.time_left}")
        self.canvas.itemconfigure(self.best_text, text=f"Best: {self.best}")
        self.canvas.tag_raise(self.score_text)
        self.canvas.tag_raise(self.timer_text)
        self.canvas.tag_raise(self.best_text)
        self.canvas.tag_raise(self.message_text)

    def end_game(self):
        self.game_over = True
        self.started = False
        self.best = max(self.best, self.score)
        if self.target_id is not None:
            self.canvas.delete(self.target_id)
            self.target_id = None
        self.update_labels()
        self.canvas.itemconfigure(
            self.message_text,
            text=f"Time up - Score {self.score}\nPress Space or click to play again",
        )


class Quis(tk.Frame):
    QUESTIONS = [
        Question("Which sea borders Israel to the west?", ["Red Sea", "Mediterranean Sea", "Dead Sea", "Black Sea"], 1),
        Question("What is the primary official language of Israel?", ["Arabic", "Hebrew", "English", "French"], 1),
        Question("Which city is known as Israel's tech and cultural hub?", ["Haifa", "Jerusalem", "Eilat", "Tel Aviv"], 3),
        Question("What currency is used in Israel?", ["Euro", "US Dollar", "New Israeli Shekel", "Pound"], 2),
        Question("Which desert covers much of southern Israel?", ["Sahara", "Gobi", "Negev", "Atacama"], 2),
    ]

    def __init__(self, root, back_command):
        super().__init__(root, bg="#0b1220")
        self.root = root
        self.back_command = back_command
        self.index = 0
        self.score = 0
        self.answered = False

        top = tk.Frame(self, bg="#0b1220")
        top.pack(fill="x", padx=8, pady=8)
        tk.Button(
            top,
            text="Back",
            font=("Segoe UI", 10, "bold"),
            fg="#f9fafb",
            bg="#374151",
            activebackground="#4b5563",
            relief="flat",
            command=self.back_command,
        ).pack(side="left")

        self.question_label = tk.Label(
            self,
            text="",
            font=("Segoe UI", 16, "bold"),
            fg="#f8fafc",
            bg="#0b1220",
            wraplength=620,
            justify="left",
            padx=12,
            pady=12,
        )
        self.question_label.pack(pady=(18, 6))

        self.var = tk.IntVar(value=-1)
        self.option_buttons = []
        for i in range(4):
            rb = tk.Radiobutton(
                self,
                text="",
                variable=self.var,
                value=i,
                font=("Segoe UI", 12),
                fg="#f8fafc",
                bg="#102030",
                selectcolor="#2563eb",
                indicatoron=False,
                width=48,
                pady=8,
                relief="flat",
            )
            rb.pack(pady=4)
            self.option_buttons.append(rb)

        controls = tk.Frame(self, bg="#0b1220")
        controls.pack(pady=12)
        self.submit_btn = tk.Button(
            controls,
            text="Submit",
            command=self.submit,
            font=("Segoe UI", 11, "bold"),
            bg="#10b981",
            fg="#051018",
            relief="flat",
            padx=12,
            pady=8,
        )
        self.submit_btn.pack(side="left", padx=6)

        self.next_btn = tk.Button(
            controls,
            text="Next",
            command=self.next_question,
            font=("Segoe UI", 11, "bold"),
            bg="#2563eb",
            fg="#f8fafc",
            relief="flat",
            padx=12,
            pady=8,
            state="disabled",
        )
        self.next_btn.pack(side="left", padx=6)

        self.score_label = tk.Label(self, text="Score: 0", font=("Segoe UI", 11, "bold"), fg="#cbd5e1", bg="#0b1220")
        self.score_label.pack(pady=(6, 12))

        self.show_question()

    def show_question(self):
        if self.index >= len(self.QUESTIONS):
            self.end_quiz()
            return
        q = self.QUESTIONS[self.index]
        self.question_label.config(text=f"Q{self.index + 1}. {q.q}")
        self.var.set(-1)
        self.answered = False
        for i, choice in enumerate(q.choices):
            self.option_buttons[i].config(text=choice, bg="#102030", state="normal")
        self.submit_btn.config(state="normal")
        self.next_btn.config(state="disabled")

    def submit(self):
        if self.answered:
            return
        sel = self.var.get()
        if sel < 0:
            return
        q = self.QUESTIONS[self.index]
        correct = q.answer
        if sel == correct:
            self.score += 1
            self.option_buttons[sel].config(bg="#14532d")
        else:
            self.option_buttons[sel].config(bg="#7f1d1d")
            self.option_buttons[correct].config(bg="#14532d")
        self.answered = True
        self.score_label.config(text=f"Score: {self.score}")
        self.submit_btn.config(state="disabled")
        self.next_btn.config(state="normal")

    def next_question(self):
        self.index += 1
        self.show_question()

    def end_quiz(self):
        for btn in self.option_buttons:
            btn.config(state="disabled")
        self.question_label.config(text=f"Quiz complete — Final score: {self.score}/{len(self.QUESTIONS)}")
        self.submit_btn.config(state="disabled")
        self.next_btn.config(text="Play again", command=self.play_again, state="normal")

    def play_again(self):
        self.index = 0
        self.score = 0
        self.score_label.config(text="Score: 0")
        self.next_btn.config(text="Next", command=self.next_question)
        self.show_question()


class SkyShooter(tk.Frame):
    W = 620
    H = 400
    PLANE_X = 70
    PLANE_H = 26
    BULLET_SPEED = 11

    def __init__(self, root, back_command):
        super().__init__(root, bg="#0f172a")
        self.root = root
        self.back_command = back_command
        self.running = True
        self.started = False
        self.game_over = False
        self.score = 0
        self.best = 0
        self.plane_y = self.H // 2
        self.bullets: list[dict] = []
        self.rocks: list[dict] = []
        self.spawn_timer = 0
        self.shoot_cooldown = 0
        self.held: set[str] = set()

        top_bar = tk.Frame(self, bg="#0f172a")
        top_bar.pack(fill="x", padx=8, pady=8)
        tk.Button(
            top_bar, text="Back", font=("Segoe UI", 10, "bold"),
            fg="#f9fafb", bg="#374151", activebackground="#4b5563",
            relief="flat", command=self.back_command,
        ).pack(side="left")
        tk.Label(
            top_bar, text="↑↓ Move · Space Shoot · M Mega Blast",
            font=("Segoe UI", 11, "bold"), fg="#cbd5e1", bg="#0f172a",
        ).pack(side="right")

        self.canvas = tk.Canvas(
            self, width=self.W, height=self.H,
            bg="#0c1a3a", highlightthickness=0,
        )
        self.canvas.pack(padx=8, pady=(0, 8))

        self.root.bind("<Up>", lambda e: self.held.add("up"))
        self.root.bind("<Down>", lambda e: self.held.add("down"))
        self.root.bind("<KeyRelease-Up>", lambda e: self.held.discard("up"))
        self.root.bind("<KeyRelease-Down>", lambda e: self.held.discard("down"))
        self.root.bind("<space>", self.handle_space)
        self.root.bind("<KeyPress-m>", self.mega_blast)
        self.root.bind("<KeyPress-M>", self.mega_blast)
        self.canvas.bind("<Button-1>", self.handle_click)

        self.score_text = self.canvas.create_text(
            12, 12, anchor="nw", fill="#f8fafc",
            font=("Segoe UI", 14, "bold"), text="Score: 0",
        )
        self.best_text = self.canvas.create_text(
            12, 36, anchor="nw", fill="#94a3b8",
            font=("Segoe UI", 10, "bold"), text="Best: 0",
        )
        self.message_text = self.canvas.create_text(
            self.W // 2, self.H // 2,
            fill="#f8fafc", font=("Segoe UI", 18, "bold"),
            text="Space or click to start", justify="center",
        )

        self.plane_id = self.canvas.create_polygon(
            self._plane_pts(), fill="#38bdf8", outline="#0ea5e9", width=2,
        )
        self.tick()

    def _plane_pts(self):
        cx, cy, h = self.PLANE_X, self.plane_y, self.PLANE_H
        return [
            cx + 30, cy,
            cx + 10, cy - 6,
            cx - 18, cy - h // 2,
            cx - 8,  cy - 4,
            cx - 28, cy,
            cx - 8,  cy + 4,
            cx - 18, cy + h // 2,
            cx + 10, cy + 6,
        ]

    def stop(self):
        self.running = False
        for seq in ("<Up>", "<Down>", "<KeyRelease-Up>", "<KeyRelease-Down>",
                    "<space>", "<KeyPress-m>", "<KeyPress-M>"):
            self.root.unbind(seq)

    def handle_space(self, event=None):
        if self.game_over:
            self._restart()
            return
        if not self.started:
            self.started = True
            self.canvas.itemconfigure(self.message_text, text="")
        self._shoot()

    def handle_click(self, event=None):
        if not self.started or self.game_over:
            self.handle_space()

    def _shoot(self):
        if self.shoot_cooldown > 0:
            return
        self.shoot_cooldown = 7
        bx = self.PLANE_X + 30
        by = self.plane_y
        bid = self.canvas.create_rectangle(
            bx, by - 3, bx + 14, by + 3, fill="#fde047", outline="",
        )
        self.bullets.append({"id": bid, "x": bx, "y": by})

    def mega_blast(self, event=None):
        if not self.started or self.game_over:
            return
        flash = self.canvas.create_rectangle(0, 0, self.W, self.H, fill="white", outline="")
        self.canvas.tag_lower(flash)
        self.after(70, lambda: self.canvas.delete(flash))
        for rock in self.rocks:
            self._pop(rock["x"], rock["y"], rock["r"])
            self.canvas.delete(rock["id"])
            self.score += 1
        self.rocks.clear()
        self.best = max(self.best, self.score)
        self._refresh_hud()

    def _pop(self, x, y, r):
        eid = self.canvas.create_oval(
            x - r - 8, y - r - 8, x + r + 8, y + r + 8,
            fill="#fb923c", outline="",
        )
        self.after(130, lambda: self.canvas.delete(eid))

    def tick(self):
        if not self.running:
            return
        if self.started and not self.game_over:
            self._step()
        self.after(20, self.tick)

    def _step(self):
        if "up" in self.held:
            self.plane_y = max(self.PLANE_H, self.plane_y - 4)
        if "down" in self.held:
            self.plane_y = min(self.H - self.PLANE_H, self.plane_y + 4)
        self.canvas.coords(self.plane_id, *self._plane_pts())

        if self.shoot_cooldown > 0:
            self.shoot_cooldown -= 1

        live_bullets = []
        for b in self.bullets:
            b["x"] += self.BULLET_SPEED
            self.canvas.coords(b["id"], b["x"], b["y"] - 3, b["x"] + 14, b["y"] + 3)
            if b["x"] < self.W:
                live_bullets.append(b)
            else:
                self.canvas.delete(b["id"])
        self.bullets = live_bullets

        self.spawn_timer += 1
        bonus = self.score // 10
        if self.spawn_timer >= max(22, 65 - bonus * 2):
            self.spawn_timer = 0
            self._spawn_rock(bonus)

        hit_bullet_ids: set[int] = set()
        live_rocks = []
        for rock in self.rocks:
            rock["x"] -= rock["speed"]
            rx, ry, r = rock["x"], rock["y"], rock["r"]
            self.canvas.coords(rock["id"], rx - r, ry - r, rx + r, ry + r)

            destroyed = False
            for b in self.bullets:
                if b["id"] in hit_bullet_ids:
                    continue
                if abs(b["x"] - rx) < r + 14 and abs(b["y"] - ry) < r + 3:
                    destroyed = True
                    hit_bullet_ids.add(b["id"])
                    self.score += 1
                    self.best = max(self.best, self.score)
                    self._pop(rx, ry, r)
                    break

            if destroyed:
                self.canvas.delete(rock["id"])
                continue

            if (rx + r > self.PLANE_X - 28 and rx - r < self.PLANE_X + 30
                    and abs(ry - self.plane_y) < r + self.PLANE_H // 2):
                self._end_game()
                return

            if rx + r > 0:
                live_rocks.append(rock)
            else:
                self.canvas.delete(rock["id"])

        self.bullets = [b for b in self.bullets if b["id"] not in hit_bullet_ids]
        for bid in hit_bullet_ids:
            self.canvas.delete(bid)
        self.rocks = live_rocks
        self._refresh_hud()

    def _spawn_rock(self, bonus: int):
        r = random.randint(12, 30)
        y = random.randint(r + 10, self.H - r - 10)
        speed = random.uniform(2.5 + bonus * 0.2, 5.0 + bonus * 0.3)
        color = random.choice(("#94a3b8", "#64748b", "#78716c", "#a8a29e"))
        rid = self.canvas.create_oval(
            self.W + r, y - r, self.W + r * 3, y + r,
            fill=color, outline="#475569", width=2,
        )
        self.rocks.append({"id": rid, "x": self.W + r, "y": y, "r": r, "speed": speed})

    def _refresh_hud(self):
        self.canvas.itemconfigure(self.score_text, text=f"Score: {self.score}")
        self.canvas.itemconfigure(self.best_text, text=f"Best: {self.best}")
        self.canvas.tag_raise(self.score_text)
        self.canvas.tag_raise(self.best_text)
        self.canvas.tag_raise(self.message_text)

    def _end_game(self):
        self.game_over = True
        self.best = max(self.best, self.score)
        self.canvas.itemconfigure(
            self.message_text,
            text=f"Game over — Score {self.score}\nSpace or click to retry",
        )

    def _restart(self):
        for b in self.bullets:
            self.canvas.delete(b["id"])
        for rock in self.rocks:
            self.canvas.delete(rock["id"])
        self.bullets.clear()
        self.rocks.clear()
        self.score = 0
        self.plane_y = self.H // 2
        self.spawn_timer = 0
        self.shoot_cooldown = 0
        self.started = False
        self.game_over = False
        self.canvas.coords(self.plane_id, *self._plane_pts())
        self._refresh_hud()
        self.canvas.itemconfigure(self.message_text, text="Space or click to start")


class Solitaire(tk.Frame):
    W, H = 510, 575
    CW, CH = 62, 88
    CS = 72
    FD, FU = 16, 22
    MX, TY, BY = 9, 10, 112

    RANKS = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
    SUITS = ['♠', '♥', '♦', '♣']
    _RV = {r: i for i, r in enumerate(['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K'])}
    _RED = {'♥', '♦'}
    _SC = {'♠': '#0f172a', '♥': '#dc2626', '♦': '#dc2626', '♣': '#0f172a'}

    def __init__(self, root, back_command):
        super().__init__(root, bg='#14532d')
        self.root = root
        self.back_command = back_command
        self.selected = None
        self.score = 0
        self.solving = False
        self.solve_job = None
        self._auto_recycled = False
        self.stock: list[dict] = []
        self.waste: list[dict] = []
        self.foundations: list[list[dict]] = [[], [], [], []]
        self.tableau: list[list[dict]] = [[] for _ in range(7)]

        top_bar = tk.Frame(self, bg='#14532d')
        top_bar.pack(fill='x', padx=8, pady=(8, 4))
        tk.Button(top_bar, text='Back', font=('Segoe UI', 10, 'bold'),
                  fg='#f9fafb', bg='#374151', activebackground='#4b5563',
                  relief='flat', command=self.back_command).pack(side='left')
        tk.Button(top_bar, text='New Game', font=('Segoe UI', 10, 'bold'),
                  fg='#f9fafb', bg='#065f46', activebackground='#047857',
                  relief='flat', command=self._new_game).pack(side='left', padx=(8, 0))
        tk.Button(top_bar, text='Auto Solve', font=('Segoe UI', 10, 'bold'),
                  fg='#f9fafb', bg='#7c3aed', activebackground='#6d28d9',
                  relief='flat', command=self.auto_solve).pack(side='left', padx=(8, 0))
        self.score_lbl = tk.Label(top_bar, text='Score: 0',
                                  font=('Segoe UI', 11, 'bold'), fg='#fde047', bg='#14532d')
        self.score_lbl.pack(side='right')

        self.canvas = tk.Canvas(self, width=self.W, height=self.H,
                                bg='#166534', highlightthickness=0)
        self.canvas.pack(padx=8, pady=(0, 8))
        self.canvas.bind('<Button-1>', self.on_click)

        self._new_game()

    def _cancel_auto_solve(self):
        self.solving = False
        if self.solve_job is not None:
            try:
                self.after_cancel(self.solve_job)
            except Exception:
                pass
            self.solve_job = None

    def stop(self):
        self._cancel_auto_solve()

    def _new_game(self):
        self._cancel_auto_solve()
        self.tableau = [[] for _ in range(7)]
        self.stock = []
        self.waste = []
        self.foundations = [[], [], [], []]
        self.selected = None
        self.score = 0
        self._build_solvable_layout()
        self._redraw()

    def _build_solvable_layout(self):
        # Build four guaranteed-solvable suit piles, each ordered so the top
        # card is the next foundation card to expose.
        columns = list(range(7))
        random.shuffle(columns)
        suit_order = list(self.SUITS)
        random.shuffle(suit_order)
        for col, suit in zip(columns[:4], suit_order):
            pile = []
            for rank in reversed(self.RANKS):
                pile.append({'suit': suit, 'rank': rank, 'face_up': True})
            self.tableau[col] = pile

    def auto_solve(self):
        if self.solving:
            return
        self.selected = None
        self.solving = True
        self._auto_recycled = False
        self._auto_solve_step()

    def _auto_solve_step(self):
        if not self.solving:
            return
        if all(len(f) == 13 for f in self.foundations):
            self.solving = False
            self.solve_job = None
            self._redraw()
            return

        progressed = (
            self._auto_move_to_foundation()
            or self._auto_move_tableau()
            or self._auto_move_from_foundation()
        )

        if progressed:
            self._auto_recycled = False
            self.selected = None
            self._redraw()
            self.solve_job = self.after(120, self._auto_solve_step)
            return

        if self.stock:
            self._deal_stock()
            self.selected = None
            self._redraw()
            self.solve_job = self.after(120, self._auto_solve_step)
            return

        if self.waste and not self._auto_recycled:
            self._deal_stock()
            self._auto_recycled = True
            self.selected = None
            self._redraw()
            self.solve_job = self.after(120, self._auto_solve_step)
            return

        self.solving = False
        self.solve_job = None

    def _top_faceup_index(self, cards):
        for idx in range(len(cards) - 1, -1, -1):
            if cards[idx]['face_up']:
                return idx
        return None

    def _auto_move_to_foundation(self):
        sources = []
        if self.waste:
            sources.append(('waste',))
        for col in range(7):
            idx = self._top_faceup_index(self.tableau[col])
            if idx is not None:
                sources.append(('tableau', col, idx))
        for src in sources:
            for fi in range(4):
                if self._move(src, ('foundation', fi)):
                    return True
        return False

    def _auto_move_tableau(self):
        empty_cols = [col for col in range(7) if not self.tableau[col]]
        for src_col in range(7):
            cards = self.tableau[src_col]
            idx = self._top_faceup_index(cards)
            if idx is None:
                continue
            src = ('tableau', src_col, idx)
            for dst_col in empty_cols:
                if dst_col == src_col:
                    continue
                if self._move(src, ('tableau_empty', dst_col)):
                    return True
            for dst_col in range(7):
                if dst_col == src_col or dst_col in empty_cols:
                    continue
                if self._move(src, ('tableau', dst_col, len(self.tableau[dst_col]) - 1)):
                    return True
        if self.waste:
            src = ('waste',)
            for dst_col in empty_cols:
                if self._move(src, ('tableau_empty', dst_col)):
                    return True
            for dst_col in range(7):
                if dst_col in empty_cols:
                    continue
                if self._move(src, ('tableau', dst_col, len(self.tableau[dst_col]) - 1)):
                    return True
        return False

    def _auto_move_from_foundation(self):
        for fi in range(4):
            pile = self.foundations[fi]
            if not pile:
                continue
            src = ('foundation', fi)
            for dst_col in range(7):
                if not self.tableau[dst_col]:
                    if self._move(src, ('tableau_empty', dst_col)):
                        return True
                elif self._move(src, ('tableau', dst_col, len(self.tableau[dst_col]) - 1)):
                    return True
        return False

    # ── drawing ──────────────────────────────────────────────────────────────

    def _redraw(self):
        self.canvas.delete('all')
        if self.stock:
            self._back(self.MX, self.TY)
        else:
            self._slot(self.MX, self.TY, '↺')
        wx = self.MX + self.CS
        if self.waste:
            self._card(wx, self.TY, self.waste[-1], self.selected == ('waste',))
        else:
            self._slot(wx, self.TY, '')
        for i in range(4):
            fx = self.MX + (3 + i) * self.CS
            if self.foundations[i]:
                self._card(fx, self.TY, self.foundations[i][-1],
                           self.selected == ('foundation', i))
            else:
                self._slot(fx, self.TY, 'A')
        for col, cards in enumerate(self.tableau):
            cx = self.MX + col * self.CS
            y = self.BY
            if not cards:
                self._slot(cx, y, '')
            for idx, card in enumerate(cards):
                sel = (self.selected is not None
                       and self.selected[0] == 'tableau'
                       and self.selected[1] == col
                       and idx >= self.selected[2])
                if card['face_up']:
                    self._card(cx, y, card, sel)
                else:
                    self._back(cx, y)
                if idx < len(cards) - 1:
                    y += self.FD if not card['face_up'] else self.FU
        self.score = sum(len(f) for f in self.foundations) * 10
        self.score_lbl.config(text=f'Score: {self.score}')
        if all(len(f) == 13 for f in self.foundations):
            self.canvas.create_rectangle(self.W // 2 - 170, self.H // 2 - 55,
                                         self.W // 2 + 170, self.H // 2 + 55,
                                         fill='#0f172a', outline='#fde047', width=3)
            self.canvas.create_text(self.W // 2, self.H // 2,
                                    text='You Win!\nClick New Game to play again',
                                    fill='#fde047', font=('Segoe UI', 20, 'bold'),
                                    justify='center')

    def _card(self, x, y, card, selected=False):
        ol = '#fbbf24' if selected else '#94a3b8'
        lw = 3 if selected else 1
        self.canvas.create_rectangle(x, y, x + self.CW, y + self.CH,
                                     fill='#f1f5f9', outline=ol, width=lw)
        fc = self._SC[card['suit']]
        label = f"{card['rank']}\n{card['suit']}"
        self.canvas.create_text(x + 5, y + 5, anchor='nw', text=label,
                                fill=fc, font=('Segoe UI', 9, 'bold'))
        self.canvas.create_text(x + self.CW // 2, y + self.CH // 2,
                                text=card['suit'], fill=fc, font=('Segoe UI', 18))
        self.canvas.create_text(x + self.CW - 5, y + self.CH - 5, anchor='se',
                                text=f"{card['suit']}\n{card['rank']}",
                                fill=fc, font=('Segoe UI', 9, 'bold'))

    def _back(self, x, y):
        self.canvas.create_rectangle(x, y, x + self.CW, y + self.CH,
                                     fill='#1e3a5f', outline='#94a3b8')
        for dy in range(6, self.CH - 4, 8):
            self.canvas.create_line(x + 4, y + dy, x + self.CW - 4, y + dy,
                                    fill='#2d5986')

    def _slot(self, x, y, label=''):
        self.canvas.create_rectangle(x, y, x + self.CW, y + self.CH,
                                     fill='#14532d', outline='#22c55e', width=1, dash=(5, 4))
        if label:
            self.canvas.create_text(x + self.CW // 2, y + self.CH // 2,
                                    text=label, fill='#4ade80', font=('Segoe UI', 16))

    # ── hit testing ──────────────────────────────────────────────────────────

    def _tab_ys(self, col):
        ys, y = [], self.BY
        for card in self.tableau[col]:
            ys.append(y)
            y += self.FD if not card['face_up'] else self.FU
        return ys

    def _hit(self, x, y):
        if self.MX <= x <= self.MX + self.CW and self.TY <= y <= self.TY + self.CH:
            return ('stock',)
        wx = self.MX + self.CS
        if wx <= x <= wx + self.CW and self.TY <= y <= self.TY + self.CH:
            return ('waste',) if self.waste else None
        for i in range(4):
            fx = self.MX + (3 + i) * self.CS
            if fx <= x <= fx + self.CW and self.TY <= y <= self.TY + self.CH:
                return ('foundation', i)
        for col in range(7):
            cx = self.MX + col * self.CS
            if not (cx <= x <= cx + self.CW):
                continue
            cards = self.tableau[col]
            if not cards:
                if self.BY <= y <= self.BY + self.CH:
                    return ('tableau_empty', col)
                continue
            ys = self._tab_ys(col)
            hit_idx = None
            for idx in range(len(cards) - 1, -1, -1):
                if y >= ys[idx]:
                    hit_idx = idx
                    break
            if hit_idx is not None and y <= ys[-1] + self.CH:
                return ('tableau', col, hit_idx)
        return None

    # ── interaction ──────────────────────────────────────────────────────────

    def on_click(self, event):
        if self.solving:
            self._cancel_auto_solve()
        target = self._hit(event.x, event.y)
        if target is None:
            self.selected = None
            self._redraw()
            return
        if target[0] == 'stock':
            self.selected = None
            self._deal_stock()
            self._redraw()
            return
        if self.selected:
            same = (target == self.selected or
                    (target[0] == 'tableau' and self.selected[0] == 'tableau'
                     and target[1] == self.selected[1]))
            if same:
                self.selected = None
                self._redraw()
                return
            if self._move(self.selected, target):
                self.selected = None
                self._redraw()
                return
            self.selected = None
        if target[0] == 'waste':
            self.selected = ('waste',)
        elif target[0] == 'foundation':
            if self.foundations[target[1]]:
                self.selected = ('foundation', target[1])
        elif target[0] == 'tableau':
            col, idx = target[1], target[2]
            card = self.tableau[col][idx]
            if card['face_up']:
                self.selected = ('tableau', col, idx)
            elif idx == len(self.tableau[col]) - 1:
                card['face_up'] = True
        self._redraw()

    def _deal_stock(self):
        if self.stock:
            card = self.stock.pop()
            card['face_up'] = True
            self.waste.append(card)
        else:
            while self.waste:
                card = self.waste.pop()
                card['face_up'] = False
                self.stock.append(card)

    def _move(self, src, dst):
        if src[0] == 'waste':
            if not self.waste:
                return False
            moving = [self.waste[-1]]
        elif src[0] == 'foundation':
            pile = self.foundations[src[1]]
            if not pile:
                return False
            moving = [pile[-1]]
        elif src[0] == 'tableau':
            moving = self.tableau[src[1]][src[2]:]
        else:
            return False
        if not moving:
            return False
        bottom = moving[0]

        if dst[0] == 'foundation':
            fi = dst[1]
            if len(moving) != 1:
                return False
            pile = self.foundations[fi]
            if not pile:
                ok = bottom['rank'] == 'A'
            else:
                ok = (bottom['suit'] == pile[-1]['suit']
                      and self._RV[bottom['rank']] == self._RV[pile[-1]['rank']] + 1)
            if not ok:
                return False
            pile.append(moving[0])
            self._remove_src(src)
            return True

        if dst[0] in ('tableau', 'tableau_empty'):
            dc = dst[1]
            if src[0] == 'tableau' and src[1] == dc:
                return False
            dest = self.tableau[dc]
            if not dest:
                ok = bottom['rank'] == 'K'
            else:
                top = dest[-1]
                if not top['face_up']:
                    return False
                ok = ((bottom['suit'] in self._RED) != (top['suit'] in self._RED)
                      and self._RV[bottom['rank']] == self._RV[top['rank']] - 1)
            if not ok:
                return False
            dest.extend(moving)
            self._remove_src(src)
            if src[0] == 'tableau':
                col = src[1]
                if self.tableau[col] and not self.tableau[col][-1]['face_up']:
                    self.tableau[col][-1]['face_up'] = True
            return True
        return False

    def _remove_src(self, src):
        if src[0] == 'waste':
            self.waste.pop()
        elif src[0] == 'foundation':
            self.foundations[src[1]].pop()
        elif src[0] == 'tableau':
            col, idx = src[1], src[2]
            del self.tableau[col][idx:]


class BrickBreaker(tk.Frame):
    W = 540
    H = 460
    PAD_W = 80
    PAD_H = 12
    BALL_R = 8
    B_COLS = 10
    B_W = 48
    B_H = 18
    B_GAP = 4
    B_TOP = 52
    B_LEFT = 12
    ROW_COLORS = ["#ef4444", "#f97316", "#eab308", "#22c55e", "#3b82f6", "#8b5cf6", "#ec4899", "#06b6d4"]
    ROW_PTS    = [7,         5,         4,         3,         2,         2,         1,         1]

    def __init__(self, root, back_command):
        super().__init__(root, bg="#0f172a")
        self.root = root
        self.back_command = back_command
        self.running = True
        self.started = False
        self.game_over = False
        self.level = 1
        self.score = 0
        self.best = 0
        self.lives = 3
        self.on_paddle = True
        self.bricks: list[dict] = []
        self.held: set[str] = set()
        self.pad_x = self.W // 2
        self.pad_y = self.H - 30
        self.ball_x = float(self.W // 2)
        self.ball_y = float(self.pad_y - self.BALL_R - self.PAD_H // 2)
        self.ball_vx = 0.0
        self.ball_vy = 0.0

        top_bar = tk.Frame(self, bg="#0f172a")
        top_bar.pack(fill="x", padx=8, pady=8)
        tk.Button(
            top_bar, text="Back", font=("Segoe UI", 10, "bold"),
            fg="#f9fafb", bg="#374151", activebackground="#4b5563",
            relief="flat", command=self.back_command,
        ).pack(side="left")
        tk.Label(
            top_bar, text="← → or Mouse · Space to launch",
            font=("Segoe UI", 11, "bold"), fg="#cbd5e1", bg="#0f172a",
        ).pack(side="right")

        self.canvas = tk.Canvas(
            self, width=self.W, height=self.H, bg="#020617", highlightthickness=0,
        )
        self.canvas.pack(padx=8, pady=(0, 8))

        self.root.bind("<Left>", lambda e: self.held.add("left"))
        self.root.bind("<Right>", lambda e: self.held.add("right"))
        self.root.bind("<KeyRelease-Left>", lambda e: self.held.discard("left"))
        self.root.bind("<KeyRelease-Right>", lambda e: self.held.discard("right"))
        self.root.bind("<space>", self.handle_space)
        self.canvas.bind("<Motion>", self.mouse_move)
        self.canvas.bind("<Button-1>", self.handle_click)

        self.score_text = self.canvas.create_text(
            8, 8, anchor="nw", fill="#f8fafc",
            font=("Segoe UI", 13, "bold"), text="Score: 0",
        )
        self.lives_text = self.canvas.create_text(
            self.W // 2, 8, anchor="n", fill="#fb7185",
            font=("Segoe UI", 13, "bold"), text="♥ ♥ ♥",
        )
        self.level_text = self.canvas.create_text(
            self.W - 8, 8, anchor="ne", fill="#fbbf24",
            font=("Segoe UI", 13, "bold"), text="Level 1",
        )
        self.best_text = self.canvas.create_text(
            8, 28, anchor="nw", fill="#64748b",
            font=("Segoe UI", 10), text="Best: 0",
        )
        self.message_text = self.canvas.create_text(
            self.W // 2, self.H // 2, fill="#f8fafc",
            font=("Segoe UI", 18, "bold"),
            text="Space or click to launch", justify="center",
        )

        half = self.PAD_W // 2
        self.pad_id = self.canvas.create_rectangle(
            self.pad_x - half, self.pad_y - self.PAD_H // 2,
            self.pad_x + half, self.pad_y + self.PAD_H // 2,
            fill="#38bdf8", outline="",
        )
        r = self.BALL_R
        self.ball_id = self.canvas.create_oval(
            self.ball_x - r, self.ball_y - r,
            self.ball_x + r, self.ball_y + r,
            fill="#f8fafc", outline="",
        )

        self._build_bricks()
        self.tick()

    def _build_bricks(self):
        for b in self.bricks:
            self.canvas.delete(b["id"])
        self.bricks.clear()
        rows = min(3 + self.level, len(self.ROW_COLORS))
        for row in range(rows):
            color = self.ROW_COLORS[row]
            pts = self.ROW_PTS[row]
            for col in range(self.B_COLS):
                x = self.B_LEFT + col * (self.B_W + self.B_GAP)
                y = self.B_TOP + row * (self.B_H + self.B_GAP)
                bid = self.canvas.create_rectangle(
                    x, y, x + self.B_W, y + self.B_H,
                    fill=color, outline="#1e293b", width=2,
                )
                self.bricks.append({"id": bid, "x": x, "y": y, "pts": pts})
        self._raise_hud()

    def stop(self):
        self.running = False
        for seq in ("<Left>", "<Right>", "<KeyRelease-Left>", "<KeyRelease-Right>", "<space>"):
            self.root.unbind(seq)

    def handle_space(self, event=None):
        if self.game_over:
            self._restart()
            return
        if not self.started:
            self.started = True
            self.canvas.itemconfigure(self.message_text, text="")
        if self.on_paddle:
            self._launch()

    def handle_click(self, event=None):
        self.handle_space()

    def mouse_move(self, event):
        half = self.PAD_W // 2
        self.pad_x = max(half, min(self.W - half, event.x))

    def _launch(self):
        self.on_paddle = False
        speed = 4.5 + self.level * 0.4
        angle = random.uniform(-0.55, 0.55)
        self.ball_vx = speed * math.sin(angle)
        self.ball_vy = -speed * math.cos(angle)

    def tick(self):
        if not self.running:
            return
        if self.started and not self.game_over:
            self._step()
        self.after(16, self.tick)

    def _step(self):
        half = self.PAD_W // 2
        if "left" in self.held:
            self.pad_x = max(half, self.pad_x - 7)
        if "right" in self.held:
            self.pad_x = min(self.W - half, self.pad_x + 7)
        self.canvas.coords(
            self.pad_id,
            self.pad_x - half, self.pad_y - self.PAD_H // 2,
            self.pad_x + half, self.pad_y + self.PAD_H // 2,
        )

        if self.on_paddle:
            self.ball_x = float(self.pad_x)
            self.ball_y = float(self.pad_y - self.BALL_R - self.PAD_H // 2)
            self._sync_ball()
            return

        self.ball_x += self.ball_vx
        self.ball_y += self.ball_vy
        r = self.BALL_R

        if self.ball_x - r <= 0:
            self.ball_x = r
            self.ball_vx = abs(self.ball_vx)
        elif self.ball_x + r >= self.W:
            self.ball_x = self.W - r
            self.ball_vx = -abs(self.ball_vx)
        if self.ball_y - r <= 0:
            self.ball_y = r
            self.ball_vy = abs(self.ball_vy)

        if (self.ball_vy > 0
                and self.pad_y - self.PAD_H // 2 - r <= self.ball_y <= self.pad_y + self.PAD_H // 2
                and self.pad_x - half <= self.ball_x <= self.pad_x + half):
            offset = (self.ball_x - self.pad_x) / half
            speed = math.hypot(self.ball_vx, self.ball_vy)
            self.ball_vx = speed * offset * 1.1
            self.ball_vy = -abs(self.ball_vy)
            self.ball_y = self.pad_y - self.PAD_H // 2 - r

        live: list[dict] = []
        hit = False
        for brick in self.bricks:
            bx, by = brick["x"], brick["y"]
            bx2, by2 = bx + self.B_W, by + self.B_H
            if bx - r < self.ball_x < bx2 + r and by - r < self.ball_y < by2 + r:
                if not hit:
                    ov_l = self.ball_x - (bx - r)
                    ov_r = (bx2 + r) - self.ball_x
                    ov_t = self.ball_y - (by - r)
                    ov_b = (by2 + r) - self.ball_y
                    if min(ov_t, ov_b) <= min(ov_l, ov_r):
                        self.ball_vy = -self.ball_vy
                    else:
                        self.ball_vx = -self.ball_vx
                    hit = True
                self.score += brick["pts"]
                self.best = max(self.best, self.score)
                self.canvas.delete(brick["id"])
            else:
                live.append(brick)
        self.bricks = live

        if self.ball_y > self.H + r:
            self.lives -= 1
            if self.lives <= 0:
                self._end_game()
                return
            self.on_paddle = True
            self.canvas.itemconfigure(self.message_text, text="Space or click to launch")

        if not self.bricks:
            self.level += 1
            self.on_paddle = True
            self._build_bricks()
            self.canvas.itemconfigure(
                self.message_text, text=f"Level {self.level}!\nSpace to launch",
            )

        self._sync_ball()
        self._refresh_hud()

    def _sync_ball(self):
        r = self.BALL_R
        self.canvas.coords(
            self.ball_id,
            self.ball_x - r, self.ball_y - r,
            self.ball_x + r, self.ball_y + r,
        )

    def _refresh_hud(self):
        hearts = ("♥ " * self.lives + "♡ " * (3 - self.lives)).strip()
        self.canvas.itemconfigure(self.score_text, text=f"Score: {self.score}")
        self.canvas.itemconfigure(self.lives_text, text=hearts)
        self.canvas.itemconfigure(self.level_text, text=f"Level {self.level}")
        self.canvas.itemconfigure(self.best_text, text=f"Best: {self.best}")
        self._raise_hud()

    def _raise_hud(self):
        for item in (self.score_text, self.lives_text, self.level_text,
                     self.best_text, self.message_text):
            self.canvas.tag_raise(item)

    def _end_game(self):
        self.game_over = True
        self.best = max(self.best, self.score)
        self.canvas.itemconfigure(
            self.message_text,
            text=f"Game over — Score {self.score}\nSpace or click to retry",
        )

    def _restart(self):
        self.score = 0
        self.lives = 3
        self.level = 1
        self.on_paddle = True
        self.ball_x = float(self.W // 2)
        self.ball_y = float(self.pad_y - self.BALL_R - self.PAD_H // 2)
        self.ball_vx = 0.0
        self.ball_vy = 0.0
        self.pad_x = self.W // 2
        self.started = False
        self.game_over = False
        self._build_bricks()
        self._refresh_hud()
        self.canvas.itemconfigure(self.message_text, text="Space or click to launch")


class Blackjack(tk.Frame):
    W, H = 620, 480
    CW, CH = 62, 88
    RANKS = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
    SUITS = ["♠", "♥", "♦", "♣"]
    _RED = {"♥", "♦"}

    def __init__(self, root, back_command):
        super().__init__(root, bg="#064e2a")
        self.root = root
        self.back_command = back_command
        self.chips = 500
        self.best = 500
        self.bet = 0
        self.deck = []
        self.player_hand = []
        self.dealer_hand = []
        self.phase = "bet"  # bet | player | done
        self.message = ""

        top_bar = tk.Frame(self, bg="#064e2a")
        top_bar.pack(fill="x", padx=8, pady=8)
        tk.Button(
            top_bar, text="Back", font=("Segoe UI", 10, "bold"),
            fg="#f9fafb", bg="#374151", activebackground="#4b5563",
            relief="flat", command=self.back_command,
        ).pack(side="left")
        self.chips_label = tk.Label(
            top_bar, text="Chips: 500  Best: 500",
            font=("Segoe UI", 12, "bold"), fg="#fde047", bg="#064e2a",
        )
        self.chips_label.pack(side="right")

        self.canvas = tk.Canvas(
            self, width=self.W, height=self.H, bg="#166534", highlightthickness=0,
        )
        self.canvas.pack(padx=8, pady=(0, 4))

        bet_frame = tk.Frame(self, bg="#064e2a")
        bet_frame.pack(fill="x", padx=8, pady=(0, 4))
        tk.Label(bet_frame, text="Bet:", font=("Segoe UI", 11, "bold"),
                 fg="#cbd5e1", bg="#064e2a").pack(side="left", padx=(0, 4))
        for amount in (5, 10, 25, 50, 100):
            tk.Button(
                bet_frame, text=f"+{amount}",
                font=("Segoe UI", 10, "bold"),
                fg="#064e2a", bg="#fde047", activebackground="#fbbf24",
                relief="flat", padx=6,
                command=lambda a=amount: self._add_bet(a),
            ).pack(side="left", padx=2)
        tk.Button(
            bet_frame, text="Clear",
            font=("Segoe UI", 10, "bold"),
            fg="#f9fafb", bg="#374151", activebackground="#4b5563",
            relief="flat", padx=6,
            command=self._clear_bet,
        ).pack(side="left", padx=(6, 0))
        self.bet_label = tk.Label(
            bet_frame, text="Bet: 0",
            font=("Segoe UI", 11, "bold"), fg="#4ade80", bg="#064e2a",
        )
        self.bet_label.pack(side="right")

        action_frame = tk.Frame(self, bg="#064e2a")
        action_frame.pack(fill="x", padx=8, pady=(0, 8))
        self.deal_btn = tk.Button(
            action_frame, text="Deal",
            font=("Segoe UI", 11, "bold"),
            fg="#064e2a", bg="#22c55e", activebackground="#16a34a",
            relief="flat", padx=14, pady=4,
            command=self._deal,
        )
        self.deal_btn.pack(side="left", padx=2)
        self.hit_btn = tk.Button(
            action_frame, text="Hit",
            font=("Segoe UI", 11, "bold"),
            fg="#f9fafb", bg="#2563eb", activebackground="#1d4ed8",
            relief="flat", padx=14, pady=4,
            state="disabled", command=self._hit,
        )
        self.hit_btn.pack(side="left", padx=2)
        self.stand_btn = tk.Button(
            action_frame, text="Stand",
            font=("Segoe UI", 11, "bold"),
            fg="#f9fafb", bg="#7c3aed", activebackground="#6d28d9",
            relief="flat", padx=14, pady=4,
            state="disabled", command=self._stand,
        )
        self.stand_btn.pack(side="left", padx=2)
        self.double_btn = tk.Button(
            action_frame, text="Double Down",
            font=("Segoe UI", 11, "bold"),
            fg="#f9fafb", bg="#b45309", activebackground="#92400e",
            relief="flat", padx=14, pady=4,
            state="disabled", command=self._double,
        )
        self.double_btn.pack(side="left", padx=2)

        self._new_deck()
        self._redraw()

    def stop(self):
        pass

    def _new_deck(self):
        self.deck = [
            {"rank": r, "suit": s}
            for s in self.SUITS
            for r in self.RANKS
        ] * 2
        random.shuffle(self.deck)

    def _card_value(self, card):
        r = card["rank"]
        if r in ("J", "Q", "K"):
            return 10
        if r == "A":
            return 11
        return int(r)

    def _hand_value(self, hand):
        total = sum(self._card_value(c) for c in hand)
        aces = sum(1 for c in hand if c["rank"] == "A")
        while total > 21 and aces:
            total -= 10
            aces -= 1
        return total

    def _deal_card(self):
        if len(self.deck) < 15:
            self._new_deck()
        return self.deck.pop()

    def _add_bet(self, amount):
        if self.phase != "bet":
            return
        if self.bet + amount <= self.chips:
            self.bet += amount
            self._redraw()

    def _clear_bet(self):
        if self.phase != "bet":
            return
        self.bet = 0
        self._redraw()

    def _deal(self):
        if self.phase == "done":
            self.phase = "bet"
            self.bet = 0
            self.message = ""
            self.player_hand = []
            self.dealer_hand = []
            self._redraw()
            return
        if self.phase != "bet" or self.bet == 0:
            return
        self.player_hand = [self._deal_card(), self._deal_card()]
        self.dealer_hand = [self._deal_card(), self._deal_card()]
        pv = self._hand_value(self.player_hand)
        dv = self._hand_value(self.dealer_hand)
        if pv == 21 or dv == 21:
            self._resolve(pv, dv)
            return
        self.phase = "player"
        self._redraw()

    def _hit(self):
        if self.phase != "player":
            return
        self.player_hand.append(self._deal_card())
        pv = self._hand_value(self.player_hand)
        if pv >= 21:
            dv = self._hand_value(self.dealer_hand)
            while dv < 17:
                self.dealer_hand.append(self._deal_card())
                dv = self._hand_value(self.dealer_hand)
            self._resolve(pv, dv)
        else:
            self.double_btn.config(state="disabled")
            self._redraw()

    def _stand(self):
        if self.phase != "player":
            return
        dv = self._hand_value(self.dealer_hand)
        while dv < 17:
            self.dealer_hand.append(self._deal_card())
            dv = self._hand_value(self.dealer_hand)
        self._resolve(self._hand_value(self.player_hand), dv)

    def _double(self):
        if self.phase != "player" or self.bet * 2 > self.chips:
            return
        self.bet *= 2
        self.player_hand.append(self._deal_card())
        dv = self._hand_value(self.dealer_hand)
        while dv < 17:
            self.dealer_hand.append(self._deal_card())
            dv = self._hand_value(self.dealer_hand)
        self._resolve(self._hand_value(self.player_hand), dv)

    def _resolve(self, pv, dv):
        player_bj = pv == 21 and len(self.player_hand) == 2
        dealer_bj = dv == 21 and len(self.dealer_hand) == 2
        if pv > 21:
            winnings, result = -self.bet, "bust"
        elif dv > 21:
            winnings, result = self.bet, "dealer_bust"
        elif player_bj and not dealer_bj:
            winnings, result = int(self.bet * 1.5), "blackjack"
        elif dealer_bj and not player_bj:
            winnings, result = -self.bet, "dealer_blackjack"
        elif pv > dv:
            winnings, result = self.bet, "win"
        elif dv > pv:
            winnings, result = -self.bet, "lose"
        else:
            winnings, result = 0, "push"
        self.chips += winnings
        self.best = max(self.best, self.chips)
        self.phase = "done"
        msgs = {
            "bust": f"Bust! You lose {abs(winnings)} chips",
            "dealer_bust": f"Dealer busts! You win {winnings} chips",
            "blackjack": f"Blackjack! You win {winnings} chips",
            "dealer_blackjack": f"Dealer blackjack — you lose {abs(winnings)} chips",
            "win": f"You win {winnings} chips!",
            "lose": f"Dealer wins — you lose {abs(winnings)} chips",
            "push": "Push — bet returned",
        }
        self.message = msgs[result]
        if self.chips <= 0:
            self.chips = 0
            self.after(1800, self._refill)
        self._redraw()

    def _refill(self):
        if self.chips == 0:
            self.chips = 500
            self.message = "Refilled to 500 chips — good luck!"
            self._redraw()

    def _hand_x(self, n):
        total = (n - 1) * 74 + self.CW
        return max(14, (self.W - total) // 2)

    def _draw_card(self, x, y, face_up, card=None):
        if not face_up:
            self.canvas.create_rectangle(x, y, x + self.CW, y + self.CH,
                                         fill="#1e3a5f", outline="#94a3b8")
            for dy in range(6, self.CH - 4, 8):
                self.canvas.create_line(x + 4, y + dy, x + self.CW - 4, y + dy,
                                        fill="#2d5986")
            return
        fc = "#dc2626" if card["suit"] in self._RED else "#0f172a"
        self.canvas.create_rectangle(x, y, x + self.CW, y + self.CH,
                                     fill="#f1f5f9", outline="#94a3b8")
        self.canvas.create_text(x + 5, y + 5, anchor="nw",
                                text=f"{card['rank']}\n{card['suit']}",
                                fill=fc, font=("Segoe UI", 9, "bold"))
        self.canvas.create_text(x + self.CW // 2, y + self.CH // 2,
                                text=card["suit"], fill=fc, font=("Segoe UI", 18))
        self.canvas.create_text(x + self.CW - 5, y + self.CH - 5, anchor="se",
                                text=f"{card['suit']}\n{card['rank']}",
                                fill=fc, font=("Segoe UI", 9, "bold"))

    def _redraw(self):
        self.canvas.delete("all")
        reveal = self.phase == "done"

        self.canvas.create_text(14, 12, anchor="nw",
                                text="DEALER", fill="#86efac", font=("Segoe UI", 11, "bold"))
        if self.dealer_hand:
            x0 = self._hand_x(len(self.dealer_hand))
            for i, card in enumerate(self.dealer_hand):
                face_up = (i == 0) or reveal
                self._draw_card(x0 + i * 74, 32, face_up, card if face_up else None)
            dv_str = (
                str(self._hand_value(self.dealer_hand)) +
                (" — Bust!" if self._hand_value(self.dealer_hand) > 21 else "")
                if reveal else
                str(self._card_value(self.dealer_hand[0])) + " + ?"
            )
            self.canvas.create_text(14, 126, anchor="nw", text=f"Value: {dv_str}",
                                    fill="#fde047", font=("Segoe UI", 10, "bold"))

        self.canvas.create_text(14, self.H - 136, anchor="nw",
                                text="YOU", fill="#86efac", font=("Segoe UI", 11, "bold"))
        if self.player_hand:
            x0 = self._hand_x(len(self.player_hand))
            for i, card in enumerate(self.player_hand):
                self._draw_card(x0 + i * 74, self.H - 116, True, card)
            pv = self._hand_value(self.player_hand)
            self.canvas.create_text(
                14, self.H - 22, anchor="sw",
                text=f"Value: {pv}" + (" — Bust!" if pv > 21 else ""),
                fill="#fde047", font=("Segoe UI", 10, "bold"),
            )

        cy = self.H // 2
        if self.phase == "bet" and not self.player_hand:
            self.canvas.create_text(
                self.W // 2, cy,
                text="Place your bet and click Deal",
                fill="#86efac", font=("Segoe UI", 16, "bold"),
            )
        elif self.phase == "done" and self.message:
            self.canvas.create_rectangle(
                self.W // 2 - 210, cy - 38,
                self.W // 2 + 210, cy + 38,
                fill="#0f172a", outline="#fde047", width=2,
            )
            self.canvas.create_text(
                self.W // 2, cy - 10,
                text=self.message,
                fill="#f8fafc", font=("Segoe UI", 13, "bold"),
                justify="center",
            )
            self.canvas.create_text(
                self.W // 2, cy + 18,
                text="Click Deal for next round",
                fill="#94a3b8", font=("Segoe UI", 10),
            )

        self.bet_label.config(text=f"Bet: {self.bet}")
        self.chips_label.config(text=f"Chips: {self.chips}  Best: {self.best}")
        self._update_buttons()

    def _update_buttons(self):
        if self.phase == "player":
            self.deal_btn.config(state="disabled")
            self.hit_btn.config(state="normal")
            self.stand_btn.config(state="normal")
            can_dbl = len(self.player_hand) == 2 and self.bet * 2 <= self.chips
            self.double_btn.config(state="normal" if can_dbl else "disabled")
        else:
            self.deal_btn.config(state="normal")
            self.hit_btn.config(state="disabled")
            self.stand_btn.config(state="disabled")
            self.double_btn.config(state="disabled")


def main():
    root = tk.Tk()
    ArcadeApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
