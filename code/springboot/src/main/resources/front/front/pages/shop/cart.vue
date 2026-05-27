<template>
	<view class="cart-container">
		<!-- 购物车列表 -->
		<view class="cart-list" v-if="cart.length > 0">
			<view class="cart-item" v-for="(item, index) in cart" :key="index">
				<view class="item-checkbox" @click="toggleSelect(item)">
					<text class="checkbox" :class="{selected: item.selected}">{{item.selected ? '✓' : ''}}</text>
				</view>
				<image class="item-image" :src="item.image" mode="aspectFill" @click="goToDetail(item)" />
				<view class="item-info">
					<text class="item-name" @click="goToDetail(item)">{{item.name}}</text>
					<text class="item-price">¥{{item.price}}</text>
					<view class="quantity-control">
						<view class="qty-btn" @click="decreaseQty(item)">-</view>
						<text class="qty-num">{{item.quantity}}</text>
						<view class="qty-btn" @click="increaseQty(item)">+</view>
					</view>
				</view>
				<view class="delete-btn" @click="removeItem(index)">删除</view>
			</view>
		</view>
		
		<!-- 空购物车 -->
		<view class="empty-cart" v-else>
			<text class="empty-icon">🛒</text>
			<text class="empty-text">购物车是空的</text>
			<view class="go-shop" @click="goShop">去逛逛</view>
		</view>
		
		<!-- 底部结算栏 -->
		<view class="bottom-bar" v-if="cart.length > 0">
			<view class="select-all" @click="toggleSelectAll">
				<text class="checkbox" :class="{selected: isSelectAll}">{{isSelectAll ? '✓' : ''}}</text>
				<text class="select-text">全选</text>
			</view>
			<view class="total-info">
				<text class="total-label">合计:</text>
				<text class="total-price">¥{{totalPrice}}</text>
			</view>
			<view class="checkout-btn" @click="checkout">结算({{selectedCount}})</view>
		</view>
	</view>
</template>

<script>
export default {
	data() {
		return {
			cart: []
		}
	},
	onShow() {
		this.loadCart();
	},
	computed: {
		isSelectAll() {
			return this.cart.length > 0 && this.cart.every(item => item.selected);
		},
		selectedCount() {
			return this.cart.filter(item => item.selected).reduce((sum, item) => sum + item.quantity, 0);
		},
		totalPrice() {
			return this.cart
				.filter(item => item.selected)
				.reduce((sum, item) => sum + item.price * item.quantity, 0)
				.toFixed(2);
		}
	},
	methods: {
		loadCart() {
			this.cart = uni.getStorageSync('shoppingCart') || [];
			// 初始化选中状态
			this.cart.forEach(item => {
				if (item.selected === undefined) {
					item.selected = true;
				}
			});
		},
		saveCart() {
			uni.setStorageSync('shoppingCart', this.cart);
		},
		toggleSelect(item) {
			item.selected = !item.selected;
			this.saveCart();
		},
		toggleSelectAll() {
			const newStatus = !this.isSelectAll;
			this.cart.forEach(item => item.selected = newStatus);
			this.saveCart();
		},
		increaseQty(item) {
			item.quantity++;
			this.saveCart();
		},
		decreaseQty(item) {
			if (item.quantity > 1) {
				item.quantity--;
				this.saveCart();
			}
		},
		removeItem(index) {
			uni.showModal({
				title: '提示',
				content: '确定删除该商品吗？',
				success: (res) => {
					if (res.confirm) {
						this.cart.splice(index, 1);
						this.saveCart();
					}
				}
			});
		},
		goToDetail(item) {
			uni.navigateTo({
				url: `/pages/shop/detail?productId=${item.id}`
			});
		},
		goShop() {
			uni.switchTab({
				url: '/pages/shop/list'
			});
		},
		checkout() {
			const selectedItems = this.cart.filter(item => item.selected);
			if (selectedItems.length === 0) {
				uni.showToast({
					title: '请选择商品',
					icon: 'none'
				});
				return;
			}
			
			uni.navigateTo({
				url: `/pages/shop/order?items=${encodeURIComponent(JSON.stringify(selectedItems))}`
			});
		}
	}
}
</script>

<style scoped>
.cart-container {
	min-height: 100vh;
	background: #f5f5f5;
	padding-bottom: 120rpx;
}

.cart-list {
	padding: 20rpx;
}

.cart-item {
	display: flex;
	align-items: center;
	background: #fff;
	border-radius: 16rpx;
	padding: 20rpx;
	margin-bottom: 20rpx;
}

.item-checkbox {
	padding: 10rpx;
}

.checkbox {
	display: inline-flex;
	align-items: center;
	justify-content: center;
	width: 40rpx;
	height: 40rpx;
	border: 2rpx solid #ddd;
	border-radius: 50%;
	font-size: 24rpx;
	color: #fff;
	background: #fff;
}

.checkbox.selected {
	background: #5657B0;
	border-color: #5657B0;
}

.item-image {
	width: 160rpx;
	height: 160rpx;
	border-radius: 12rpx;
	margin: 0 20rpx;
}

.item-info {
	flex: 1;
	position: relative;
}

.item-name {
	font-size: 28rpx;
	color: #333;
	display: block;
	margin-bottom: 10rpx;
}

.item-price {
	font-size: 32rpx;
	color: #ff6b6b;
	font-weight: bold;
}

.quantity-control {
	position: absolute;
	bottom: 0;
	left: 0;
	display: flex;
	align-items: center;
}

.qty-btn {
	width: 50rpx;
	height: 50rpx;
	background: #f5f5f5;
	border-radius: 8rpx;
	display: flex;
	align-items: center;
	justify-content: center;
	font-size: 32rpx;
	color: #666;
}

.qty-num {
	width: 60rpx;
	text-align: center;
	font-size: 28rpx;
	color: #333;
}

.delete-btn {
	color: #ff6b6b;
	font-size: 26rpx;
	padding: 10rpx;
}

.empty-cart {
	display: flex;
	flex-direction: column;
	align-items: center;
	padding: 200rpx 0;
}

.empty-icon {
	font-size: 120rpx;
	margin-bottom: 30rpx;
}

.empty-text {
	font-size: 32rpx;
	color: #999;
	margin-bottom: 40rpx;
}

.go-shop {
	padding: 20rpx 60rpx;
	background: #5657B0;
	color: #fff;
	border-radius: 40rpx;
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

.select-all {
	display: flex;
	align-items: center;
	gap: 10rpx;
}

.select-text {
	font-size: 28rpx;
	color: #666;
}

.total-info {
	flex: 1;
	display: flex;
	align-items: center;
	justify-content: center;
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

.checkout-btn {
	padding: 20rpx 40rpx;
	background: #5657B0;
	color: #fff;
	border-radius: 40rpx;
	font-size: 28rpx;
}
</style>
