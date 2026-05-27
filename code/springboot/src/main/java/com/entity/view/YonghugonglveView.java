package com.entity.view;

import com.entity.YonghugonglveEntity;

import com.baomidou.mybatisplus.annotations.TableName;
import org.apache.commons.beanutils.BeanUtils;
import java.lang.reflect.InvocationTargetException;

import java.io.Serializable;
 

/**
 * 用户攻略
 * 后端返回视图实体辅助类   
 * （通常后端关联的表或者自定义的字段需要返回使用）
 * @author 
 * @email 
 * @date 2030-02-11 16:46:55
 */
@TableName("yonghugonglve")
public class YonghugonglveView  extends YonghugonglveEntity implements Serializable {
	private static final long serialVersionUID = 1L;

	public YonghugonglveView(){
	}
 
 	public YonghugonglveView(YonghugonglveEntity yonghugonglveEntity){
 	try {
			BeanUtils.copyProperties(this, yonghugonglveEntity);
		} catch (IllegalAccessException | InvocationTargetException e) {
			// TODO Auto-generated catch block
			e.printStackTrace();
		}
 		
	}
}
