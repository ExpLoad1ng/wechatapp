package com.dao;

import com.entity.YonghugonglveEntity;
import com.baomidou.mybatisplus.mapper.BaseMapper;
import java.util.List;
import java.util.Map;
import com.baomidou.mybatisplus.mapper.Wrapper;
import com.baomidou.mybatisplus.plugins.pagination.Pagination;

import org.apache.ibatis.annotations.Param;
import com.entity.vo.YonghugonglveVO;
import com.entity.view.YonghugonglveView;


/**
 * 用户攻略
 * 
 * @author 
 * @email 
 * @date 2030-02-11 16:46:55
 */
public interface YonghugonglveDao extends BaseMapper<YonghugonglveEntity> {
	
	List<YonghugonglveVO> selectListVO(@Param("ew") Wrapper<YonghugonglveEntity> wrapper);
	
	YonghugonglveVO selectVO(@Param("ew") Wrapper<YonghugonglveEntity> wrapper);
	
	List<YonghugonglveView> selectListView(@Param("ew") Wrapper<YonghugonglveEntity> wrapper);

	List<YonghugonglveView> selectListView(Pagination page,@Param("ew") Wrapper<YonghugonglveEntity> wrapper);
	
	YonghugonglveView selectView(@Param("ew") Wrapper<YonghugonglveEntity> wrapper);
	

}
