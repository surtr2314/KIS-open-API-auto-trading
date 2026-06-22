import time
from datetime import datetime
from api_client import APIClient
from market_data import get_current_price
from account import get_balance_and_holdings
from orders import place_order
from config import SYMBOL, PRICE_OFFSET, POLLING_INTERVAL
from logger import get_logger

logger = get_logger("trader")

def is_trading_window() -> bool:
    now = datetime.now().time()
    start_time = datetime.strptime("09:10", "%H:%M").time()
    end_time = datetime.strptime("15:30", "%H:%M").time()
    return start_time <= now <= end_time

def run_trading_loop(client: APIClient):
    logger.info("Starting automated trading loop...")
    
    while True:
        now = datetime.now().time()
        end_time = datetime.strptime("15:30", "%H:%M").time()
        start_time = datetime.strptime("09:10", "%H:%M").time()
        
        if now > end_time:
            logger.info("Trading window closed (after 15:30). Shutting down.")
            break
            
        if now < start_time:
            logger.info("Waiting for trading window to open (09:10)...")
            time.sleep(60)
            continue

        try:
            # 1. 현재가 조회
            current_price = get_current_price(client, SYMBOL)
            if not current_price:
                time.sleep(POLLING_INTERVAL)
                continue
                
            logger.info(f"Current Price of {SYMBOL}: {current_price} KRW")

            # 2. 매매 전 잔고 조회
            pre_balance = get_balance_and_holdings(client, SYMBOL)
            logger.info(f"[Pre-Order] Holdings: {pre_balance['holdings']}, Cash: {pre_balance['cash']}")

            # 3. 주문 계산 및 실행
            buy_price = current_price - PRICE_OFFSET
            sell_price = current_price + PRICE_OFFSET
            order_qty = 1 # 테스트용 1주 고정

            # 현금이 충분한지 간략히 확인 후 매수
            if pre_balance['cash'] >= buy_price * order_qty:
                place_order(client, SYMBOL, buy_price, order_qty, "BUY")
            else:
                logger.info("Not enough cash for buy order.")

            # 주식이 있는지 확인 후 매도
            if pre_balance['holdings'] >= order_qty:
                place_order(client, SYMBOL, sell_price, order_qty, "SELL")
            else:
                logger.info("Not enough holdings for sell order.")

            # 4. 체결 확인을 위한 대기 및 잔고 재조회
            logger.info("Waiting briefly to check execution status...")
            time.sleep(5) # 체결 및 시스템 반영 대기
            
            post_balance = get_balance_and_holdings(client, SYMBOL)
            logger.info(f"[Post-Order] Holdings: {post_balance['holdings']}, Cash: {post_balance['cash']}")
            
            # 실행 여부 추정 로직
            if post_balance['holdings'] != pre_balance['holdings'] or post_balance['cash'] != pre_balance['cash']:
                logger.info("Execution confirmed: Balance or holdings have changed.")
            else:
                logger.info("No execution detected (orders may be pending in order book).")

        except Exception as e:
            logger.error(f"Unexpected error in trading loop: {e}")

        # 5. 폴링 간격 대기
        logger.info(f"Sleeping for {POLLING_INTERVAL} seconds...")
        time.sleep(POLLING_INTERVAL)