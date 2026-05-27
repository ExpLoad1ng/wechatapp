package com.entity.vo;

import com.entity.LvyouyoujiEntity;

import com.baomidou.mybatisplus.annotations.TableName;
import java.util.Date;
import org.springframework.format.annotation.DateTimeFormat;

import com.fasterxml.jackson.annotation.JsonFormat;
import java.io.Serializable;
 

/**
 * 旅游游记
 * 手机端接口返回实体辅助类 
 * （主要作用去除一些不必要的字段）
 * @author 
 * @email 
 * @date 2030-02-11 16:46:55
 */
public class LvyouyoujiVO  implements Serializable {
	private static final long serialVersionUID = 1L;

	 			
	/**
	 * 游记封面
	 */
	
	private String youjifengmian;
		
	/**
	 * 出发地
	 */
	
	private String chufadi;
		
	/**
	 * 目的地
	 */
	
	private String mudedi;
		
	/**
	 * 出行时间
	 */
	
	private String chuxingshijian;
		
	/**
	 * 出行天数
	 */
	
	private String chuxingtianshu;
		
	/**
	 * 行程主题
	 */
	
	private String xingchengzhuti;
		
	/**
	 * 途径景点
	 */
	
	private String tujingjingdian;
		
	/**
	 * 注意事项
	 */
	
	private String zhuyishixiang;
		
	/**
	 * 游记内容
	 */
	
	private String youjineirong;
		
	/**
	 * 发布日期
	 */
		
	@JsonFormat(locale="zh", timezone="GMT+8", pattern="yyyy-MM-dd HH:mm:ss")
	@DateTimeFormat 
	private Date faburiqi;
				
	
	/**
	 * 设置：游记封面
	 */
	 
	public void setYoujifengmian(String youjifengmian) {
		this.youjifengmian = youjifengmian;
	}
	
	/**
	 * 获取：游记封面
	 */
	public String getYoujifengmian() {
		return youjifengmian;
	}
				
	
	/**
	 * 设置：出发地
	 */
	 
	public void setChufadi(String chufadi) {
		this.chufadi = chufadi;
	}
	
	/**
	 * 获取：出发地
	 */
	public String getChufadi() {
		return chufadi;
	}
				
	
	/**
	 * 设置：目的地
	 */
	 
	public void setMudedi(String mudedi) {
		this.mudedi = mudedi;
	}
	
	/**
	 * 获取：目的地
	 */
	public String getMudedi() {
		return mudedi;
	}
				
	
	/**
	 * 设置：出行时间
	 */
	 
	public void setChuxingshijian(String chuxingshijian) {
		this.chuxingshijian = chuxingshijian;
	}
	
	/**
	 * 获取：出行时间
	 */
	public String getChuxingshijian() {
		return chuxingshijian;
	}
				
	
	/**
	 * 设置：出行天数
	 */
	 
	public void setChuxingtianshu(String chuxingtianshu) {
		this.chuxingtianshu = chuxingtianshu;
	}
	
	/**
	 * 获取：出行天数
	 */
	public String getChuxingtianshu() {
		return chuxingtianshu;
	}
				
	
	/**
	 * 设置：行程主题
	 */
	 
	public void setXingchengzhuti(String xingchengzhuti) {
		this.xingchengzhuti = xingchengzhuti;
	}
	
	/**
	 * 获取：行程主题
	 */
	public String getXingchengzhuti() {
		return xingchengzhuti;
	}
				
	
	/**
	 * 设置：途径景点
	 */
	 
	public void setTujingjingdian(String tujingjingdian) {
		this.tujingjingdian = tujingjingdian;
	}
	
	/**
	 * 获取：途径景点
	 */
	public String getTujingjingdian() {
		return tujingjingdian;
	}
				
	
	/**
	 * 设置：注意事项
	 */
	 
	public void setZhuyishixiang(String zhuyishixiang) {
		this.zhuyishixiang = zhuyishixiang;
	}
	
	/**
	 * 获取：注意事项
	 */
	public String getZhuyishixiang() {
		return zhuyishixiang;
	}
				
	
	/**
	 * 设置：游记内容
	 */
	 
	public void setYoujineirong(String youjineirong) {
		this.youjineirong = youjineirong;
	}
	
	/**
	 * 获取：游记内容
	 */
	public String getYoujineirong() {
		return youjineirong;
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
