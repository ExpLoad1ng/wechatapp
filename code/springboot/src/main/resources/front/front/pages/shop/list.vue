<template>
	<view class="shop-container">
		<!-- 搜索栏 -->
		<view class="search-bar">
			<input 
				type="text" 
				class="search-input" 
				v-model="searchKeyword" 
				placeholder="搜索商品..." 
				@confirm="onSearch"
			/>
			<view class="search-btn" @click="onSearch">搜索</view>
		</view>
		
		<!-- 分类标签 -->
		<scroll-view scroll-x="true" class="category-scroll">
			<view class="category-list">
				<view 
					class="category-item" 
					:class="{active: currentCategory === index}"
					v-for="(cat, index) in categories" 
					:key="index"
					@click="selectCategory(index)"
				>
					{{cat.name}}
				</view>
			</view>
		</scroll-view>
		
		<!-- 商品列表 -->
		<scroll-view scroll-y="true" class="product-list">
			<view class="product-grid">
				<view 
					class="product-item" 
					v-for="(product, index) in filteredProducts" 
					:key="index"
					@click="goToDetail(product)"
				>
					<image class="product-image" :src="product.image" mode="aspectFill" />
					<view class="product-info">
						<text class="product-name">{{product.name}}</text>
						<text class="product-desc">{{product.description}}</text>
						<view class="product-bottom">
							<text class="product-price">¥{{product.price}}</text>
							<view class="add-cart-btn" @click.stop="addToCart(product)">加入购物车</view>
						</view>
					</view>
				</view>
			</view>
			
			<view class="empty-tips" v-if="filteredProducts.length === 0">
				<text>暂无商品</text>
			</view>
		</scroll-view>
		
		<!-- 购物车悬浮按钮 -->
		<view class="cart-float" @click="goToCart">
			<text class="cart-icon">🛒</text>
			<view class="cart-badge" v-if="cartCount > 0">{{cartCount > 99 ? '99+' : cartCount}}</view>
		</view>
	</view>
</template>

<script>
export default {
	data() {
		return {
			searchKeyword: '',
			currentCategory: 0,
			categories: [
				{name: '全部', id: 'all'},
				{name: '零食', id: 'snacks'},
				{name: '饮料', id: 'drinks'},
				{name: '特产', id: 'specialty'},
				{name: '纪念品', id: 'souvenirs'}
			],
			products: [
				{
					id: 1,
					name: '南阳烙画书签',
					description: '精美手工烙画，收藏送礼佳品',
					price: 29.9,
					stock: 100,
					image: 'https://img.freepik.com/free-photo/bookmark-with-minimalist-designs_23-2148947018.jpg?w=400&h=300&fit=crop',
					category: 'specialty'
				},
				{
					id: 2,
					name: '南阳黄牛肉干',
					description: '传统工艺，口感劲道',
					price: 68.0,
					stock: 50,
					image: 'https://img.freepik.com/free-photo/dried-beef-beef-jerky_1339-133012.jpg?w=400&h=300&fit=crop',
					category: 'snacks'
				},
				{
					id: 3,
					name: '猕猴桃果汁',
					description: '西峡特产，纯天然无添加',
					price: 12.8,
					stock: 200,
					image: 'https://img.freepik.com/free-photo/fresh-kiwi-juice-glass_1339-142004.jpg?w=400&h=300&fit=crop',
					category: 'drinks'
				},
				{
					id: 4,
					name: '镇平烧鸡',
					description: '百年老字号，香酥可口',
					price: 88.0,
					stock: 30,
					image: 'https://img.freepik.com/free-photo/roasted-chicken_1339-134994.jpg?w=400&h=300&fit=crop',
					category: 'snacks'
				},
				{
					id: 5,
					name: '内乡马山油茶',
					description: '传统风味，香浓可口',
					price: 35.0,
					stock: 80,
					image: 'https://img.freepik.com/free-photo/instant-noodles-with-vegetables_1339-134983.jpg?w=400&h=300&fit=crop',
					category: 'specialty'
				},
				{
					id: 6,
					name: '南阳玉雕摆件',
					description: '独山玉雕，工艺精湛',
					price: 168.0,
					stock: 20,
					image: 'https://img.freepik.com/free-photo/jade-carving-artwork_1339-135000.jpg?w=400&h=300&fit=crop',
					category: 'souvenirs'
				},
				{
					id: 7,
					name: '矿物质矿泉水',
					description: '天然山泉水，清甜甘冽',
					price: 3.5,
					stock: 500,
					image: 'https://img.freepik.com/free-photo/bottles-of-water_1339-134987.jpg?w=400&h=300&fit=crop',
					category: 'drinks'
				},
				{
					id: 8,
					name: '卧龙玉液酒',
					description: '52度浓香型白酒，500ml',
					price: 128.0,
					stock: 60,
					image: 'https://img.freepik.com/free-photo/liquor-bottles_1339-134990.jpg?w=400&h=300&fit=crop',
					category: 'drinks'
				},
				{
					id: 9,
					name: '香菇脆片',
					description: '即食零食，健康美味',
					price: 25.0,
					stock: 120,
					image: 'https://img.freepik.com/free-photo/crispy-mushroom-snacks_1339-134996.jpg?w=400&h=300&fit=crop',
					category: 'snacks'
				},
				{
					id: 10,
					name: '艾草足浴包',
					description: '养生保健，舒缓疲劳',
					price: 18.8,
					stock: 150,
					image: 'https://img.freepik.com/free-photo/herbal-tea-bags_1339-134999.jpg?w=400&h=300&fit=crop',
					category: 'souvenirs'
				}
			],
			cart: []
		}
	},
	computed: {
		filteredProducts() {
			let result = this.products;
			// 按分类筛选
			if (this.currentCategory > 0) {
				const catId = this.categories[this.currentCategory].id;
				result = result.filter(p => p.category === catId);
			}
			// 按关键词搜索
			if (this.searchKeyword) {
				const keyword = this.searchKeyword.toLowerCase();
				result = result.filter(p => 
					p.name.toLowerCase().includes(keyword) || 
					p.description.toLowerCase().includes(keyword)
				);
			}
			return result;
		},
		cartCount() {
			return this.cart.reduce((sum, item) => sum + item.quantity, 0);
		}
	},
	onShow() {
		// 从本地存储读取购物车
		const savedCart = uni.getStorageSync('shoppingCart');
		if (savedCart) {
			this.cart = savedCart;
		}
	},
	methods: {
		selectCategory(index) {
			this.currentCategory = index;
		},
		onSearch() {
			// 搜索功能已通过计算属性实现
			uni.showToast({
				title: '搜索完成',
				icon: 'success'
			});
		},
		goToDetail(product) {
			uni.navigateTo({
				url: `/pages/shop/detail?productId=${product.id}`
			});
		},
		addToCart(product) {
			const existingItem = this.cart.find(item => item.id === product.id);
			if (existingItem) {
				existingItem.quantity++;
			} else {
				this.cart.push({
					...product,
					quantity: 1
				});
			}
			// 保存到本地存储
			uni.setStorageSync('shoppingCart', this.cart);
			uni.showToast({
				title: '已加入购物车',
				icon: 'success'
			});
		},
		goToCart() {
			uni.navigateTo({
				url: '/pages/shop/cart'
			});
		}
	}
}
</script>

<style scoped>
.shop-container {
	display: flex;
	flex-direction: column;
	height: 100vh;
	background: #f5f5f5;
}

.search-bar {
	display: flex;
	padding: 20rpx 30rpx;
	background: #fff;
	gap: 20rpx;
}

.search-input {
	flex: 1;
	height: 70rpx;
	background: #f5f5f5;
	border-radius: 35rpx;
	padding: 0 30rpx;
	font-size: 28rpx;
}

.search-btn {
	width: 120rpx;
	height: 70rpx;
	background: #5657B0;
	color: #fff;
	border-radius: 35rpx;
	display: flex;
	align-items: center;
	justify-content: center;
	font-size: 28rpx;
}

.category-scroll {
	background: #fff;
	white-space: nowrap;
	padding: 20rpx 0;
}

.category-list {
	display: inline-flex;
	padding: 0 20rpx;
	gap: 20rpx;
}

.category-item {
	display: inline-block;
	padding: 16rpx 32rpx;
	background: #f5f5f5;
	border-radius: 30rpx;
	font-size: 28rpx;
	color: #666;
	white-space: nowrap;
}

.category-item.active {
	background: #5657B0;
	color: #fff;
}

.product-list {
	flex: 1;
	padding: 20rpx;
}

.product-grid {
	display: flex;
	flex-wrap: wrap;
	gap: 20rpx;
}

.product-item {
	width: calc(50% - 10rpx);
	background: #fff;
	border-radius: 16rpx;
	overflow: hidden;
}

.product-image {
	width: 100%;
	height: 300rpx;
}

.product-info {
	padding: 20rpx;
}

.product-name {
	font-size: 30rpx;
	font-weight: bold;
	color: #333;
	display: block;
	margin-bottom: 10rpx;
}

.product-desc {
	font-size: 24rpx;
	color: #999;
	display: block;
	margin-bottom: 15rpx;
	overflow: hidden;
	text-overflow: ellipsis;
	white-space: nowrap;
}

.product-bottom {
	display: flex;
	justify-content: space-between;
	align-items: center;
}

.product-price {
	font-size: 36rpx;
	color: #ff6b6b;
	font-weight: bold;
}

.add-cart-btn {
	padding: 12rpx 20rpx;
	background: #5657B0;
	color: #fff;
	border-radius: 20rpx;
	font-size: 24rpx;
}

.empty-tips {
	text-align: center;
	padding: 100rpx;
	color: #999;
	font-size: 28rpx;
}

.cart-float {
	position: fixed;
	right: 30rpx;
	bottom: 150rpx;
	width: 100rpx;
	height: 100rpx;
	background: #5657B0;
	border-radius: 50%;
	display: flex;
	align-items: center;
	justify-content: center;
	box-shadow: 0 8rpx 20rpx rgba(86, 87, 176, 0.3);
}

.cart-icon {
	font-size: 48rpx;
}

.cart-badge {
	position: absolute;
	top: -10rpx;
	right: -10rpx;
	min-width: 40rpx;
	height: 40rpx;
	background: #ff6b6b;
	color: #fff;
	border-radius: 20rpx;
	font-size: 24rpx;
	display: flex;
	align-items: center;
	justify-content: center;
	padding: 0 10rpx;
}
</style>
