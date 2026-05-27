package com.dao;

import com.entity.YonghuyoujiEntity;
import com.baomidou.mybatisplus.mapper.BaseMapper;
import java.util.List;
import java.util.Map;
import com.baomidou.mybatisplus.mapper.Wrapper;
import com.baomidou.mybatisplus.plugins.pagination.Pagination;

import org.apache.ibatis.annotations.Param;
import com.entity.vo.YonghuyoujiVO;
import com.entity.view.YonghuyoujiView;


/**
 * 用户游记
 * 
 * @author 
 * @email 
 * @date 2030-02-11 16:46:55
 */
public interface YonghuyoujiDao extends BaseMapper<YonghuyoujiEntity> {
	
	List<YonghuyoujiVO> selectListVO(@Param("ew") Wrapper<YonghuyoujiEntity> wrapper);
	
	YonghuyoujiVO selectVO(@Param("ew") Wrapper<YonghuyoujiEntity> wrapper);
	
	List<YonghuyoujiView> selectListView(@Param("ew") Wrapper<YonghuyoujiEntity> wrapper);

	List<YonghuyoujiView> selectListView(Pagination page,@Param("ew") Wrapper<YonghuyoujiEntity> wrapper);
	
	YonghuyoujiView selectView(@Param("ew") Wrapper<YonghuyoujiEntity> wrapper);
	

}
