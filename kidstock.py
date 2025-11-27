import random
import time
import math

# --- 模擬資料庫結構 (就像連接到 MySQL) ---

class Stock:
    """模擬股票資料表的結構"""
    def __init__(self, symbol: str, name: str, initial_price: int, volatility: float):
        self.symbol = symbol  # 股票代號 (例如: '🚀')
        self.name = name      # 股票名稱
        self.price = initial_price # 當前價格 (星星幣/股), 變為整數
        self.volatility = volatility # 價格波動性 (0.01 = 1%)

class User:
    """模擬使用者資料表的結構"""
    def __init__(self, user_id: int, name: str, initial_coins: int):
        self.user_id = user_id
        self.name = name
        self.star_coins = initial_coins # 持有的星星幣, 變為整數
        # 投資組合: {股票代號: 數量}
        self.portfolio = {}

# 全局資料儲存 (模擬資料庫的表格)
# 鍵值儲存結構，就像在 MySQL 中使用主鍵查詢
STOCKS = {}
USERS = {}

# --- 系統初始化 ---

def initialize_system():
    """初始化系統，建立一些魔法股票和一位玩家"""
    print("🌟 歡迎來到兒童魔法投資樂園！ 🌟")
    print("-----------------------------------")

    # 建立魔法股票，初始價格全部改為整數
    STOCKS['🚀'] = Stock('🚀', '火箭升空股', 10, 0.05)
    STOCKS['💰'] = Stock('💰', '金幣掉落股', 5, 0.03)
    STOCKS['🍎'] = Stock('🍎', '魔法蘋果股', 20, 0.08)
    STOCKS['🦄'] = Stock('🦄', '獨角獸夢想股', 50, 0.01)

    print("市場上已有這些可愛的魔法股票：")
    for stock in STOCKS.values():
        print(f"  [{stock.symbol}] {stock.name}: {stock.price} 星星幣")

    # 建立一個玩家，初始資金改整數
    player_name = "小投資家"
    initial_coins = 100
    USERS[1] = User(1, player_name, initial_coins)
    
    print(f"\n🎉 玩家 {player_name} 加入遊戲！")
    print(f"你的起始資金是 {initial_coins} 星星幣。\n")
    print("-----------------------------------")

# --- 核心交易邏輯 ---

def update_stock_prices():
    """隨機更新所有股票的價格，模擬市場波動"""
    print("✨ 市場魔法發動！股票價格開始波動... ✨")
    for stock in STOCKS.values():
        # 價格變動範圍: 股價 * 波動性 * (隨機 - 0.5) * 2
        change_percentage = stock.volatility * (random.random() - 0.5) * 2
        new_price_float = stock.price * (1 + change_percentage)
        
        # 將新價格四捨五入到最接近的整數 (用 round() 或 math.floor/ceil)
        # 這裡使用 round 讓價格波動更接近
        new_price = round(new_price_float)
        
        # 確保價格不會低於 1 星星幣 (作為最小單位)
        stock.price = max(1, new_price)
        
        # 顯示波動結果
        change_str = "⬆️ 上漲" if change_percentage > 0 else "⬇️ 下跌"
        # 顯示時不需要小數點
        print(f"  [{stock.symbol}] {stock.name}: 變動 {change_percentage*100:.2f}%, 新價格 {stock.price} 星星幣 {change_str}")
    print("-----------------------------------")

def display_market():
    """顯示當前市場上的所有股票價格"""
    print("\n💰 當前魔法股票市場價格 💰")
    print("-----------------------------------")
    # 調整欄位寬度以適應整數
    print(f"{'代號':<4}{'名稱':<10}{'價格 (星星幣)':>8}")
    print("-----------------------------------")
    for stock in STOCKS.values():
        # 顯示時不需要小數點
        print(f"{stock.symbol:<4}{stock.name:<10}{stock.price:>8}")
    print("-----------------------------------")

def display_portfolio(user: User):
    """顯示玩家的資產和投資組合"""
    # 總資產計算使用整數
    total_asset = user.star_coins
    
    print(f"\n🎒 {user.name} 的魔法背包 (投資組合) 🎒")
    print("-----------------------------------")
    # 顯示時不需要小數點
    print(f"⭐️ 星星幣餘額: {user.star_coins}")
    print("-----------------------------------")
    
    if not user.portfolio:
        print("你的背包裡還沒有魔法股票喔！快去購買吧！")
    else:
        # 調整欄位寬度以適應整數
        print(f"{'股票':<4}{'持有數量':>6}{'當前股價':>7}{'總市值':>8}")
        print("-----------------------------------")
        for symbol, quantity in user.portfolio.items():
            stock = STOCKS.get(symbol)
            if stock and quantity > 0:
                # 市值計算使用整數
                market_value = stock.price * quantity
                total_asset += market_value
                # 顯示時不需要小數點
                print(f"{symbol:<4}{quantity:>6}{stock.price:>7}{market_value:>8}")
        print("-----------------------------------")
    
    # 顯示時不需要小數點
    print(f"💰 總資產估計 (星星幣 + 市值): {total_asset} 💰")
    print("-----------------------------------")

def buy_stock(user: User):
    """購買股票功能"""
    display_market()
    
    symbol = input("請輸入你想購買的魔法股票代號 (例如: 🚀): ").upper().strip()
    if symbol not in STOCKS:
        print("❌ 錯誤：沒有這支魔法股票代號！")
        return
        
    stock = STOCKS[symbol]
    
    try:
        # 股價顯示為整數
        quantity = int(input(f"你想購買多少股 {stock.name} ({stock.price} 星星幣/股)？請輸入數量: "))
    except ValueError:
        print("❌ 錯誤：數量必須是整數！")
        return
        
    if quantity <= 0:
        print("❌ 錯誤：數量必須大於 0！")
        return

    # 成本計算使用整數
    cost = quantity * stock.price
    
    if cost > user.star_coins:
        # 餘額和成本顯示為整數
        print(f"💸 喔不！你的星星幣 ({user.star_coins}) 不夠支付 {cost} 的花費！")
        print("你需要賺更多星星幣或少買一點。")
        return

    # 執行交易
    user.star_coins -= cost
    user.portfolio[symbol] = user.portfolio.get(symbol, 0) + quantity
    
    # 股價和餘額顯示為整數
    print(f"\n✅ 恭喜！你成功以 {stock.price} 星星幣/股，購買了 {quantity} 股 {stock.name}！")
    print(f"你現在還剩下 {user.star_coins} 星星幣。")


def sell_stock(user: User):
    """出售股票功能"""
    display_portfolio(user)
    
    if not any(q > 0 for q in user.portfolio.values()):
        print("你的背包裡沒有可以出售的魔法股票喔！")
        return

    symbol = input("請輸入你想出售的魔法股票代號 (例如: 🚀): ").upper().strip()
    if symbol not in STOCKS:
        print("❌ 錯誤：沒有這支魔法股票代號！")
        return
        
    stock = STOCKS[symbol]
    held_quantity = user.portfolio.get(symbol, 0)

    if held_quantity == 0:
        print(f"❌ 錯誤：你沒有持有 {stock.name}！")
        return

    try:
        # 股價顯示為整數
        quantity = int(input(f"你持有 {held_quantity} 股 {stock.name}。你想出售多少股 ({stock.price} 星星幣/股)？請輸入數量: "))
    except ValueError:
        print("❌ 錯誤：數量必須是整數！")
        return
        
    if quantity <= 0 or quantity > held_quantity:
        print(f"❌ 錯誤：出售數量必須大於 0，且不能超過你持有的數量 ({held_quantity})！")
        return

    # 收益計算使用整數
    revenue = quantity * stock.price
    user.star_coins += revenue
    user.portfolio[symbol] -= quantity
    
    # 清理投資組合中數量為零的股票
    if user.portfolio[symbol] == 0:
        del user.portfolio[symbol] 
    
    # 股價、收益和餘額顯示為整數
    print(f"\n✅ 成功！你以 {stock.price} 星星幣/股，出售了 {quantity} 股 {stock.name}！")
    print(f"你賺到了 {revenue} 星星幣。現在總共有 {user.star_coins} 星星幣。")

# --- 主程式迴圈 (童趣介面) ---

def main_menu():
    """主菜單和遊戲迴圈"""
    current_user = USERS[1] # 取得當前玩家

    while True:
        print("\n===================================")
        print("🌈 魔法投資樂園 主菜單 🌈")
        print("===================================")
        # 餘額顯示為整數
        print(f"玩家: {current_user.name} | 星星幣: {current_user.star_coins}")
        print("-----------------------------------")
        print("1. 🔍 查看市場股票價格")
        print("2. 🛒 購買魔法股票 (投資)")
        print("3. 💰 出售魔法股票 (獲利)")
        print("4. 💼 查看我的魔法背包 (投資組合)")
        print("5. 🔄 模擬市場時間流逝 (更新股價)")
        print("6. ❌ 離開遊戲")
        print("-----------------------------------")

        choice = input("請輸入你的選擇 (1-6): ").strip()
        
        print("\n" + "=" * 35)

        if choice == '1':
            display_market()
        elif choice == '2':
            buy_stock(current_user)
        elif choice == '3':
            sell_stock(current_user)
        elif choice == '4':
            display_portfolio(current_user)
        elif choice == '5':
            update_stock_prices()
            # 讓小朋友感受時間流逝
            time.sleep(1) 
            print("🚀 市場波動結束，回到主菜單。")
        elif choice == '6':
            print("👋 謝謝你的投資！期待你下次再來魔法投資樂園玩！")
            break
        else:
            print("🤔 咦？請輸入 1 到 6 的有效數字喔！")

if __name__ == "__main__":
    initialize_system()
    main_menu()