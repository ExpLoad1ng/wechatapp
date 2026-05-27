<template>
	<view class="orders-container">
		<!-- 状态标签 -->
		<scroll-view scroll-x="true" class="status-tabs">
			<view 
				class="status-tab" 
				:class="{active: currentStatus === 'all'}"
				@click="changeStatus('all')"
			>全部</view>
			<view 
				class="status-tab" 
				:class="{active: currentStatus === 'pending'}"
				@click="changeStatus('pending')"
			>待支付</view>
			<view 
				class="status-tab" 
				:class="{active: currentStatus === 'paid'}"
				@click="changeStatus('paid')"
			>待发货</view>
			<view 
				class="status-tab" 
				:class="{active: currentStatus === 'shipped'}"
				@click="changeStatus('shipped')"
			>待收货</view>
			<view 
				class="status-tab" 
				:class="{active: currentStatus === 'completed'}"
				@click="changeStatus('completed')"
			>已完成</view>
		</scroll-view>
		
		<!-- 订单列表 -->
		<scroll-view scroll-y="true" class="order-list">
			<view class="order-card" v-for="(order, index) in filteredOrders" :key="index">
				<view class="order-header">
					<text class="order-no">订单号: {{order.orderNo}}</text>
					<text class="order-status" :class="order.status">{{order.statusText}}</text>
				</view>
				
				<view class="order-goods">
					<view class="goods-item" v-for="(item, idx) in order.items" :key="idx">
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
				
				<view class="order-footer">
				<view class="order-info">
					<text class="order-time">{{order.createTime}}</text>
					<view class="order-price-info">
						<text class="order-original-price" v-if="order.originalPrice && order.originalPrice !== order.totalPrice">¥{{order.originalPrice}}</text>
						<text class="order-total">合计: ¥{{order.totalPrice}}</text>
					</view>
				</view>
				<!-- 积分支付标签 -->
				<view class="points-tag" v-if="order.usePointsPay">
					<text>积分抵扣 {{order.deductedPoints}}积分</text>
				</view>
				<view class="order-actions">
					<view class="action-btn secondary" @click="viewDetail(order)">查看详情</view>
					<view class="action-btn primary" v-if="order.status === 'pending'" @click="goPay(order)">去支付</view>
					<view class="action-btn primary" v-if="order.status === 'paid'" @click="confirmShip(order)">发货</view>
					<view class="action-btn primary" v-if="order.status === 'shipped'" @click="confirmReceive(order)">确认收货</view>
				</view>
			</view>
			</view>
			
			<view class="empty-orders" v-if="filteredOrders.length === 0">
				<text class="empty-icon">📦</text>
				<text class="empty-text">暂无订单</text>
			</view>
		</scroll-view>
	</view>
</template>

<script>
export default {
	data() {
		return {
			orders: [],
			currentStatus: 'all'
		}
	},
	computed: {
		filteredOrders() {
			if (this.currentStatus === 'all') {
				return this.orders;
			}
			return this.orders.filter(order => order.status === this.currentStatus);
		}
	},
	onShow() {
		this.loadOrders();
	},
	onLoad(options) {
		if (options.status) {
			this.currentStatus = options.status;
		}
	},
	methods: {
		loadOrders() {
			this.orders = uni.getStorageSync('myOrders') || [];
		},
		saveOrders() {
			uni.setStorageSync('myOrders', this.orders);
		},
		changeStatus(status) {
			this.currentStatus = status;
		},
		viewDetail(order) {
			uni.showModal({
				title: '订单详情',
				content: `订单号: ${order.orderNo}\n收货人: ${order.address.name}\n联系电话: ${order.address.phone}\n收货地址: ${order.address.detail}\n下单时间: ${order.createTime}\n备注: ${order.remark || '无'}`,
				showCancel: false
			});
		},
		goPay(order) {
			uni.navigateTo({
				url: `/pages/pay-confirm/pay-confirm?orderNo=${order.orderNo}&amount=${order.totalPrice}`
			});
		},
		confirmShip(order) {
			uni.showModal({
				title: '发货确认',
				content: '确认已发货？',
				success: (res) => {
					if (res.confirm) {
						order.status = 'shipped';
						order.statusText = '待收货';
						order.shipTime = new Date().toLocaleString();
						this.saveOrders();
						uni.showToast({
							title: '已发货',
							icon: 'success'
						});
					}
				}
			});
		},
		confirmReceive(order) {
			uni.showModal({
				title: '确认收货',
				content: '确认已收到商品吗？',
				success: (res) => {
					if (res.confirm) {
						order.status = 'completed';
						order.statusText = '已完成';
						order.receiveTime = new Date().toLocaleString();
						this.saveOrders();
						uni.showToast({
							title: '已确认收货',
							icon: 'success'
						});
					}
				}
			});
		}
	}
}
</script>

<style scoped>
.orders-container {
	min-height: 100vh;
	background: #f5f5f5;
}

.status-tabs {
	background: #fff;
	white-space: nowrap;
	padding: 20rpx 0;
	border-bottom: 1rpx solid #f5f5f5;
}

.status-tab {
	display: inline-block;
	padding: 16rpx 32rpx;
	font-size: 28rpx;
	color: #666;
	white-space: nowrap;
}

.status-tab.active {
	color: #5657B0;
	font-weight: bold;
	border-bottom: 4rpx solid #5657B0;
}

.order-list {
	padding: 20rpx;
}

.order-card {
	background: #fff;
	border-radius: 16rpx;
	margin-bottom: 20rpx;
	overflow: hidden;
}

.order-header {
	display: flex;
	justify-content: space-between;
	align-items: center;
	padding: 20rpx;
	border-bottom: 1rpx solid #f5f5f5;
}

.order-no {
	font-size: 26rpx;
	color: #999;
}

.order-status {
	font-size: 28rpx;
	color: #5657B0;
	font-weight: bold;
}

.order-status.pending {
	color: #ff9500;
}

.order-status.paid {
	color: #5657B0;
}

.order-status.shipped {
	color: #007aff;
}

.order-status.completed {
	color: #34c759;
}

.order-goods {
	padding: 20rpx;
}

.goods-item {
	display: flex;
	padding: 15rpx 0;
	border-bottom: 1rpx solid #f5f5f5;
}

.goods-item:last-child {
	border-bottom: none;
}

.goods-image {
	width: 120rpx;
	height: 120rpx;
	border-radius: 8rpx;
	margin-right: 15rpx;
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
}

.goods-bottom {
	display: flex;
	justify-content: space-between;
	align-items: center;
}

.goods-price {
	font-size: 28rpx;
	color: #ff6b6b;
	font-weight: bold;
}

.goods-qty {
	font-size: 26rpx;
	color: #999;
}

.order-footer {
	padding: 20rpx;
	border-top: 1rpx solid #f5f5f5;
}

.order-info {
	display: flex;
	justify-content: space-between;
	margin-bottom: 15rpx;
}

.order-time {
	font-size: 24rpx;
	color: #999;
}

.order-price-info {
	display: flex;
	align-items: center;
	gap: 10rpx;
}

.order-original-price {
	font-size: 24rpx;
	color: #999;
	text-decoration: line-through;
}

.order-total {
	font-size: 28rpx;
	color: #333;
	font-weight: bold;
}

.points-tag {
	display: inline-block;
	padding: 8rpx 16rpx;
	background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
	color: #fff;
	border-radius: 20rpx;
	font-size: 22rpx;
	margin-top: 10rpx;
	margin-bottom: 15rpx;
}

.order-actions {
	display: flex;
	justify-content: flex-end;
	gap: 20rpx;
}

.action-btn {
	padding: 12rpx 30rpx;
	border-radius: 30rpx;
	font-size: 26rpx;
}

.action-btn.secondary {
	background: #f5f5f5;
	color: #666;
}

.action-btn.primary {
	background: #5657B0;
	color: #fff;
}

.empty-orders {
	display: flex;
	flex-direction: column;
	align-items: center;
	padding: 200rpx 0;
}

.empty-icon {
	font-size: 100rpx;
	margin-bottom: 20rpx;
}

.empty-text {
	font-size: 28rpx;
	color: #999;
}
</style>
