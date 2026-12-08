func maxProfit(prices []int) int {
	var max_profit int
	max_profit = 0

	min_price := prices[0]

	for _, price_rn := range prices {
		// update lowest price
		if price_rn < min_price {
			min_price = price_rn
		} 

		// count profit
		profit := price_rn - min_price

		// update max profit
		if profit > max_profit {
			max_profit = profit
		}
	}

	return max_profit
}
