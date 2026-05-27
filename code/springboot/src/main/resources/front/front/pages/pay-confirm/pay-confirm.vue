<template>
	<view class="container">
		<!-- 支付金额 -->
		<view class="price-content">
			<text class="price-label">支付金额</text>
			<text class="price-value">¥{{amount}}</text>
		</view>
		
		<!-- 积分支付信息 -->
		<view class="points-info" v-if="usePoints">
			<view class="points-row">
				<text class="points-label">积分抵扣</text>
				<text class="points-value">-{{deductedPoints}}积分</text>
			</view>
			<view class="points-row">
				<text class="points-label">抵扣金额</text>
				<text class="points-value deduct">-¥{{(deductedPoints/100).toFixed(2)}}</text>
			</view>
		</view>
		
		<!-- 订单号 -->
		<view class="order-info">
			<text class="info-label">订单号</text>
			<text class="info-value">{{orderNo}}</text>
		</view>
		
		<!-- 支付方式 -->
		<view class="pay-type-content">
			<view class="pay-title">选择支付方式</view>
			<view 
				class="pay-type-item" 
				:class="{selected: selectedPayType === 'weixin'}"
				@click="selectPayType('weixin')"
			>
				<view class="pay-left">
					<text class="pay-icon">💳</text>
					<text class="pay-name">微信支付</text>
				</view>
				<view class="pay-check" :class="{checked: selectedPayType === 'weixin'}">
					<text v-if="selectedPayType === 'weixin'">✓</text>
				</view>
			</view>
			
			<view 
				class="pay-type-item" 
				:class="{selected: selectedPayType === 'zhifubao'}"
				@click="selectPayType('zhifubao')"
			>
				<view class="pay-left">
					<text class="pay-icon">💳</text>
					<text class="pay-name">支付宝支付</text>
				</view>
				<view class="pay-check" :class="{checked: selectedPayType === 'zhifubao'}">
					<text v-if="selectedPayType === 'zhifubao'">✓</text>
				</view>
			</view>
		</view>
		
		<!-- 提交按钮 -->
		<view class="buton-content">
			<view class="submit-btn" @tap="submitTap">确认支付</view>
		</view>
	</view>
</template>
<script>
	export default {
		data() {
			return {
				orderNo: '',
				amount: '0.00',
				selectedPayType: 'weixin',
				usePoints: false,
				deductedPoints: 0,
				paymentSuccess: false // 标记支付是否成功
			}
		},
		onLoad(options) {
			if (options.orderNo) {
				this.orderNo = options.orderNo;
			}
			if (options.amount) {
				this.amount = options.amount;
			}
			if (options.usePoints === 'true') {
				this.usePoints = true;
			}
			if (options.deductedPoints) {
				this.deductedPoints = parseInt(options.deductedPoints);
			}
		},
		onUnload() {
			// 页面卸载时检查订单状态，如果还没支付则返还积分
			this.returnPointsIfNotPaid();
		},
		methods: {
			selectPayType(type) {
				this.selectedPayType = type;
			},
			returnPointsIfNotPaid() {
				// 如果支付已经成功，不需要返还积分
				if (this.paymentSuccess) {
					return;
				}
				
				if (!this.usePoints || this.deductedPoints <= 0) {
					return;
				}
				
				let orders = uni.getStorageSync('myOrders') || [];
				const orderIndex = orders.findIndex(o => o.orderNo === this.orderNo);
				
				if (orderIndex > -1 && orders[orderIndex].status === 'pending') {
					// 订单还没支付，返还积分
					let userPoints = uni.getStorageSync('userPoints') || 5000;
					userPoints = parseInt(userPoints) + this.deductedPoints;
					uni.setStorageSync('userPoints', userPoints);
					
					// 更新订单，标记积分已返还
					orders[orderIndex].pointsReturned = true;
					uni.setStorageSync('myOrders', orders);
				}
			},
			async submitTap() {
				var that = this;
				uni.showModal({
					title: '提示',
					content: '是否确认支付',
					success: function(res) {
						if (res.confirm) {
							// 显示加载中
							uni.showLoading({
								title: '支付中...'
							});
							
							// 模拟支付过程
							setTimeout(() => {
								uni.hideLoading();
								
								// 更新订单状态
								let orders = uni.getStorageSync('myOrders') || [];
								const orderIndex = orders.findIndex(o => o.orderNo === that.orderNo);
								if (orderIndex > -1) {
									orders[orderIndex].status = 'paid';
									orders[orderIndex].statusText = '待发货';
									orders[orderIndex].payTime = new Date().toLocaleString();
									orders[orderIndex].payType = that.selectedPayType === 'weixin' ? '微信支付' : '支付宝支付';
									orders[orderIndex].pointsReturned = false;
									uni.setStorageSync('myOrders', orders);
								}
								
								// 标记支付成功，避免 onUnload 时返还积分
								that.paymentSuccess = true;
								
								uni.showToast({
									title: '支付成功',
									icon: 'success',
									duration: 2000
								});
								
								// 跳转到订单页面
								setTimeout(() => {
									uni.redirectTo({
										url: '/pages/shop/my-orders?status=paid'
									});
								}, 2000);
							}, 1500);
						}
					}
				});
			}
		}
	};
</script>
<style lang="scss" scoped>
	.container {
		padding: 30rpx;
		min-height: 100vh;
		background: #f5f5f5;
	}
	
	.price-content {
		display: flex;
		flex-direction: column;
		align-items: center;
		padding: 60rpx 30rpx;
		background: #fff;
		border-radius: 16rpx;
		margin-bottom: 20rpx;
	}
	
	.price-label {
		font-size: 28rpx;
		color: #666;
		margin-bottom: 20rpx;
	}
	
	.price-value {
		font-size: 56rpx;
		font-weight: bold;
		color: #ff6b6b;
	}
	
	.points-info {
		background: #fff;
		border-radius: 16rpx;
		padding: 30rpx;
		margin-bottom: 20rpx;
	}
	
	.points-row {
		display: flex;
		justify-content: space-between;
		padding: 15rpx 0;
	}
	
	.points-label {
		font-size: 28rpx;
		color: #666;
	}
	
	.points-value {
		font-size: 28rpx;
		color: #333;
		font-weight: bold;
	}
	
	.points-value.deduct {
		color: #52c41a;
	}
	
	.order-info {
		display: flex;
		justify-content: space-between;
		align-items: center;
		padding: 30rpx;
		background: #fff;
		border-radius: 16rpx;
		margin-bottom: 20rpx;
	}
	
	.info-label {
		font-size: 28rpx;
		color: #666;
	}
	
	.info-value {
		font-size: 28rpx;
		color: #333;
		font-family: monospace;
	}
	
	.pay-type-content {
		background: #fff;
		border-radius: 16rpx;
		padding: 30rpx;
	}
	
	.pay-title {
		font-size: 32rpx;
		font-weight: bold;
		color: #333;
		margin-bottom: 30rpx;
	}
	
	.pay-type-item {
		display: flex;
		align-items: center;
		justify-content: space-between;
		padding: 30rpx 0;
		border-bottom: 1rpx solid #f5f5f5;
	}
	
	.pay-type-item:last-child {
		border-bottom: none;
	}
	
	.pay-type-item.selected {
		background: rgba(86, 87, 176, 0.05);
		margin: 0 -30rpx;
		padding: 30rpx;
		border-radius: 8rpx;
	}
	
	.pay-left {
		display: flex;
		align-items: center;
		gap: 20rpx;
	}
	
	.pay-icon {
		font-size: 48rpx;
	}
	
	.pay-name {
		font-size: 30rpx;
		color: #333;
	}
	
	.pay-check {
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
	
	.pay-check.checked {
		background: #5657B0;
		border-color: #5657B0;
	}
	
	.buton-content {
		margin-top: 60rpx;
	}
	
	.submit-btn {
		width: 100%;
		height: 90rpx;
		background: #5657B0;
		color: #fff;
		border-radius: 45rpx;
		display: flex;
		align-items: center;
		justify-content: center;
		font-size: 32rpx;
		font-weight: bold;
	}
</style>
