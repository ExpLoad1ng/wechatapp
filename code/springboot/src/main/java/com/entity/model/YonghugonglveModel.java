package com.entity.model;

import com.entity.YonghugonglveEntity;

import com.baomidou.mybatisplus.annotations.TableName;
import java.util.Date;
import org.springframework.format.annotation.DateTimeFormat;

import com.fasterxml.jackson.annotation.JsonFormat;
import java.io.Serializable;
 

/**
 * 用户攻略
 * 接收传参的实体类  
 *（实际开发中配合移动端接口开发手动去掉些没用的字段， 后端一般用entity就够用了） 
 * 取自ModelAndView 的model名称
 * @author 
 * @email 
 * @date 2030-02-11 16:46:55
 */
public class YonghugonglveModel  implements Serializable {
	private static final long serialVersionUID = 1L;

	 			
	/**
	 * 景点封面
	 */
	
	private String jingdianfengmian;
		
	/**
	 * 景点地址
	 */
	
	private String jingdiandizhi;
		
	/**
	 * 交通方式
	 */
	
	private String jiaotongfangshi;
		
	/**
	 * 费用预算
	 */
	
	private String feiyongyusuan;
		
	/**
	 * 游玩天数
	 */
	
	private Integer youwantianshu;
		
	/**
	 * 附近美食
	 */
	
	private String fujinmeishi;
		
	/**
	 * 附近酒店
	 */
	
	private String fujinjiudian;
		
	/**
	 * 攻略详情
	 */
	
	private String gonglvexiangqing;
		
	/**
	 * 账号
	 */
	
	private String zhanghao;
		
	/**
	 * 姓名
	 */
	
	private String xingming;
		
	/**
	 * 发布日期
	 */
		
	@JsonFormat(locale="zh", timezone="GMT+8", pattern="yyyy-MM-dd HH:mm:ss")
	@DateTimeFormat 
	private Date faburiqi;
				
	
	/**
	 * 设置：景点封面
	 */
	 
	public void setJingdianfengmian(String jingdianfengmian) {
		this.jingdianfengmian = jingdianfengmian;
	}
	
	/**
	 * 获取：景点封面
	 */
	public String getJingdianfengmian() {
		return jingdianfengmian;
	}
				
	
	/**
	 * 设置：景点地址
	 */
	 
	public void setJingdiandizhi(String jingdiandizhi) {
		this.jingdiandizhi = jingdiandizhi;
	}
	
	/**
	 * 获取：景点地址
	 */
	public String getJingdiandizhi() {
		return jingdiandizhi;
	}
				
	
	/**
	 * 设置：交通方式
	 */
	 
	public void setJiaotongfangshi(String jiaotongfangshi) {
		this.jiaotongfangshi = jiaotongfangshi;
	}
	
	/**
	 * 获取：交通方式
	 */
	public String getJiaotongfangshi() {
		return jiaotongfangshi;
	}
				
	
	/**
	 * 设置：费用预算
	 */
	 
	public void setFeiyongyusuan(String feiyongyusuan) {
		this.feiyongyusuan = feiyongyusuan;
	}
	
	/**
	 * 获取：费用预算
	 */
	public String getFeiyongyusuan() {
		return feiyongyusuan;
	}
				
	
	/**
	 * 设置：游玩天数
	 */
	 
	public void setYouwantianshu(Integer youwantianshu) {
		this.youwantianshu = youwantianshu;
	}
	
	/**
	 * 获取：游玩天数
	 */
	public Integer getYouwantianshu() {
		return youwantianshu;
	}
				
	
	/**
	 * 设置：附近美食
	 */
	 
	public void setFujinmeishi(String fujinmeishi) {
		this.fujinmeishi = fujinmeishi;
	}
	
	/**
	 * 获取：附近美食
	 */
	public String getFujinmeishi() {
		return fujinmeishi;
	}
				
	
	/**
	 * 设置：附近酒店
	 */
	 
	public void setFujinjiudian(String fujinjiudian) {
		this.fujinjiudian = fujinjiudian;
	}
	
	/**
	 * 获取：附近酒店
	 */
	public String getFujinjiudian() {
		return fujinjiudian;
	}
				
	
	/**
	 * 设置：攻略详情
	 */
	 
	public void setGonglvexiangqing(String gonglvexiangqing) {
		this.gonglvexiangqing = gonglvexiangqing;
	}
	
	/**
	 * 获取：攻略详情
	 */
	public String getGonglvexiangqing() {
		return gonglvexiangqing;
	}
				
	
	/**
	 * 设置：账号
	 */
	 
	public void setZhanghao(String zhanghao) {
		this.zhanghao = zhanghao;
	}
	
	/**
	 * 获取：账号
	 */
	public String getZhanghao() {
		return zhanghao;
	}
				
	
	/**
	 * 设置：姓名
	 */
	 
	public void setXingming(String xingming) {
		this.xingming = xingming;
	}
	
	/**
	 * 获取：姓名
	 */
	public String getXingming() {
		return xingming;
	}
				
	
	/**
	 * 设置：发布日期
	 */
	 
	public void setFaburiqi(Date faburiqi) {
		this.faburiqi = faburiqi;
	}
	
	/**
	 * 获取：发布日期
	 */
	public Date getFaburiqi() {
		return faburiqi;
	}
			
}
