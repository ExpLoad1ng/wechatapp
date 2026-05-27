<template>
	<view class="order-container">
		<!-- 收货地址 -->
		<view class="address-section">
			<view class="address-icon">📍</view>
			<view class="address-info">
				<view class="address-user">
					<text class="user-name">{{address.name}}</text>
					<text class="user-phone">{{address.phone}}</text>
				</view>
				<text class="address-detail">{{address.detail}}</text>
			</view>
		</view>
		
		<!-- 商品列表 -->
		<view class="goods-section">
			<text class="section-title">商品信息</text>
			<view class="goods-list">
				<view class="goods-item" v-for="(item, index) in orderItems" :key="index">
					<image class="goods-image" :src="item.image" mode="aspectFill" />
					<view class="goods-info">
						<text class="goods-name">{{item.name}}</text>
						<view class="goods-bottom">
							<text class="goods-price">¥{{item.price}}</text>
							<text class="goods-qty">x{{item.quantity}}</text>
						</view>
					</view>
				</view>
			</view>
		</view>
		
		<!-- 订单信息 -->
		<view class="order-info">
			<view class="info-row">
				<text class="info-label">商品总价</text>
				<text class="info-value">¥{{totalPrice}}</text>
			</view>
			<view class="info-row">
				<text class="info-label">运费</text>
				<text class="info-value">¥{{shippingFee}}</text>
			</view>
			
			<!-- 积分支付选项 -->
			<view class="points-option" @click="togglePointsPay">
				<view class="points-left">
					<view class="checkbox" :class="{checked: usePointsPay}">
						<text v-if="usePointsPay">✓</text>
					</view>
					<text class="points-text">使用积分支付</text>
					<text class="points-available">(可用{{userPoints}}积分)</text>
				</view>
				<text class="points-deduct" v-if="usePointsPay">-{{maxDeductPoints}}积分</text>
			</view>
			
			<!-- 积分抵扣显示 -->
			<view class="info-row" v-if="usePointsPay">
				<text class="info-label">积分抵扣</text>
				<text class="info-value deduct">-¥{{(maxDeductPoints/100).toFixed(2)}}</text>
			</view>
			
			<view class="info-row total">
				<text class="info-label">合计</text>
				<text class="info-value price">¥{{finalOrderTotal}}</text>
			</view>
		</view>
		
		<!-- 订单备注 -->
		<view class="remark-section">
			<text class="remark-label">订单备注</text>
			<input 
				class="remark-input" 
				v-model="remark" 
				placeholder="选填，可备注特殊需求" 
				placeholder-class="remark-placeholder"
			/>
		</view>
		
		<!-- 底部提交栏 -->
		<view class="bottom-bar">
			<view class="total-info">
				<text class="total-label">实付款:</text>
				<text class="total-price">¥{{orderTotal}}</text>
			</view>
			<view class="submit-btn" @click="submitOrder">提交订单</view>
		</view>
	</view>
</template>

<script>
export default {
	data() {
		return {
			orderItems: [],
			address: {
				name: '张三',
				phone: '138****8888',
				detail: '河南省南阳市卧龙区xxx路xxx号'
			},
			remark: '',
			shippingFee: 0,
			usePointsPay: false,
			userPoints: 0
		}
	},
	computed: {
		totalPrice() {
			return this.orderItems
				.reduce((sum, item) => sum + item.price * item.quantity, 0)
				.toFixed(2);
		},
		orderTotal() {
			return (parseFloat(this.totalPrice) + this.shippingFee).toFixed(2);
		},
		maxDeductPoints() {
			const orderTotalInPoints = Math.floor(parseFloat(this.orderTotal) * 100);
			return Math.min(orderTotalInPoints, this.userPoints);
		},
		finalOrderTotal() {
			if (this.usePointsPay) {
				const deductAmount = this.maxDeductPoints / 100;
				return Math.max(0, parseFloat(this.orderTotal) - deductAmount).toFixed(2);
			}
			return this.orderTotal;
		}
	},
	onLoad(options) {
		this.loadUserPoints();
		if (options.items) {
			try {
				this.orderItems = JSON.parse(decodeURIComponent(options.items));
			} catch (e) {
				console.error('解析订单商品失败', e);
				uni.showToast({
					title: '数据加载失败',
					icon: 'none'
				});
			}
		}
	},
	onShow() {
		this.loadUserPoints();
	},
	methods: {
		loadUserPoints() {
			let points = uni.getStorageSync('userPoints');
			if (points === null || points === undefined || points === '' || points === 'null') {
				this.userPoints = 5000;
				uni.setStorageSync('userPoints', 5000);
			} else {
				let parsedPoints = parseInt(points);
				if (isNaN(parsedPoints)) {
					this.userPoints = 5000;
					uni.setStorageSync('userPoints', 5000);
				} else {
					this.userPoints = parsedPoints;
				}
			}
		},
		togglePointsPay() {
			this.usePointsPay = !this.usePointsPay;
			if (this.usePointsPay && this.userPoints <= 0) {
				uni.showToast({
					title: '积分不足',
					icon: 'none'
				});
				this.usePointsPay = false;
			}
		},
		submitOrder() {
			if (this.orderItems.length === 0) {
				uni.showToast({
					title: '订单商品为空',
					icon: 'none'
				});
				return;
			}
			
			// 如果使用积分支付，先扣除积分
			let deductedPoints = 0;
			if (this.usePointsPay) {
				deductedPoints = this.maxDeductPoints;
				this.userPoints -= deductedPoints;
				uni.setStorageSync('userPoints', this.userPoints);
			}
			
			// 创建订单
			const order = {
				id: Date.now(),
				orderNo: 'DD' + Date.now(),
				items: this.orderItems,
				totalPrice: this.finalOrderTotal,
				originalPrice: this.orderTotal,
				usePointsPay: this.usePointsPay,
				deductedPoints: deductedPoints,
				address: this.address,
				remark: this.remark,
				status: 'pending',
				statusText: '待支付',
				createTime: new Date().toLocaleString(),
				payTime: null
			};
			
			// 保存到本地存储
			let orders = uni.getStorageSync('myOrders') || [];
			orders.unshift(order);
			uni.setStorageSync('myOrders', orders);
			
			// 清空购物车中已购买的商品
			let cart = uni.getStorageSync('shoppingCart') || [];
			const boughtIds = this.orderItems.map(item => item.id);
			cart = cart.filter(item => !boughtIds.includes(item.id));
			uni.setStorageSync('shoppingCart', cart);
			
			// 跳转到支付确认页面
			uni.navigateTo({
				url: `/pages/pay-confirm/pay-confirm?orderNo=${order.orderNo}&amount=${order.totalPrice}&usePoints=${this.usePointsPay}&deductedPoints=${deductedPoints}`
			});
		}
	}
}
</script>

<style scoped>
.order-container {
	min-height: 100vh;
	background: #f5f5f5;
	padding-bottom: 120rpx;
}

.address-section {
	display: flex;
	align-items: center;
	background: #fff;
	padding: 30rpx;
	margin-bottom: 20rpx;
}

.address-icon {
	font-size: 48rpx;
	margin-right: 20rpx;
}

.address-info {
	flex: 1;
}

.address-user {
	display: flex;
	gap: 20rpx;
	margin-bottom: 10rpx;
}

.user-name {
	font-size: 32rpx;
	font-weight: bold;
	color: #333;
}

.user-phone {
	font-size: 28rpx;
	color: #666;
}

.address-detail {
	font-size: 28rpx;
	color: #999;
}

.goods-section {
	background: #fff;
	padding: 30rpx;
	margin-bottom: 20rpx;
}

.section-title {
	font-size: 32rpx;
	font-weight: bold;
	color: #333;
	display: block;
	margin-bottom: 20rpx;
}

.goods-list {
	display: flex;
	flex-direction: column;
	gap: 20rpx;
}

.goods-item {
	display: flex;
	padding: 20rpx;
	background: #f9f9f9;
	border-radius: 12rpx;
}

.goods-image {
	width: 150rpx;
	height: 150rpx;
	border-radius: 12rpx;
	margin-right: 20rpx;
}

.goods-info {
	flex: 1;
	display: flex;
	flex-direction: column;
	justify-content: space-between;
}

.goods-name {
	font-size: 28rpx;
	color: #333;
	display: block;
	margin-bottom: 10rpx;
}

.goods-bottom {
	display: flex;
	justify-content: space-between;
	align-items: center;
}

.goods-price {
	font-size: 32rpx;
	color: #ff6b6b;
	font-weight: bold;
}

.goods-qty {
	font-size: 28rpx;
	color: #999;
}

.order-info {
	background: #fff;
	padding: 30rpx;
	margin-bottom: 20rpx;
}

.info-row {
	display: flex;
	justify-content: space-between;
	padding: 20rpx 0;
	border-bottom: 1rpx solid #f5f5f5;
}

.info-row:last-child {
	border-bottom: none;
}

.info-label {
	font-size: 28rpx;
	color: #666;
}

.info-value {
	font-size: 28rpx;
	color: #333;
}

.info-row.total .info-label {
	font-weight: bold;
	color: #333;
}

.info-value.price {
	font-size: 36rpx;
	color: #ff6b6b;
	font-weight: bold;
}

.info-value.deduct {
	color: #52c41a;
}

.points-option {
	display: flex;
	justify-content: space-between;
	align-items: center;
	padding: 20rpx 0;
	border-top: 1rpx solid #f5f5f5;
	border-bottom: 1rpx solid #f5f5f5;
	margin: 20rpx 0;
}

.points-left {
	display: flex;
	align-items: center;
	gap: 15rpx;
}

.checkbox {
	width: 40rpx;
	height: 40rpx;
	border: 2rpx solid #ddd;
	border-radius: 50%;
	display: flex;
	align-items: center;
	justify-content: center;
	font-size: 24rpx;
	color: #fff;
}

.checkbox.checked {
	background: #5657B0;
	border-color: #5657B0;
}

.points-text {
	font-size: 28rpx;
	color: #333;
}

.points-available {
	font-size: 24rpx;
	color: #999;
}

.points-deduct {
	font-size: 28rpx;
	color: #ff6b6b;
	font-weight: bold;
}

.remark-section {
	background: #fff;
	padding: 30rpx;
}

.remark-label {
	font-size: 28rpx;
	color: #666;
	display: block;
	margin-bottom: 15rpx;
}

.remark-input {
	width: 100%;
	height: 70rpx;
	background: #f5f5f5;
	border-radius: 12rpx;
	padding: 0 20rpx;
	font-size: 28rpx;
}

.bottom-bar {
	position: fixed;
	bottom: 0;
	left: 0;
	right: 0;
	height: 100rpx;
	background: #fff;
	display: flex;
	align-items: center;
	padding: 0 30rpx;
	box-shadow: 0 -2rpx 10rpx rgba(0,0,0,0.05);
}

.total-info {
	flex: 1;
	display: flex;
	align-items: center;
	gap: 10rpx;
}

.total-label {
	font-size: 28rpx;
	color: #666;
}

.total-price {
	font-size: 36rpx;
	color: #ff6b6b;
	font-weight: bold;
}

.submit-btn {
	padding: 20rpx 50rpx;
	background: #5657B0;
	color: #fff;
	border-radius: 40rpx;
	font-size: 28rpx;
}
</style>
