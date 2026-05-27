package com.dao;

import com.entity.DiscussyonghuyoujiEntity;
import com.baomidou.mybatisplus.mapper.BaseMapper;
import java.util.List;
import java.util.Map;
import com.baomidou.mybatisplus.mapper.Wrapper;
import com.baomidou.mybatisplus.plugins.pagination.Pagination;

import org.apache.ibatis.annotations.Param;
import com.entity.vo.DiscussyonghuyoujiVO;
import com.entity.view.DiscussyonghuyoujiView;


/**
 * 用户游记评论表
 * 
 * @author 
 * @email 
 * @date 2030-02-11 16:46:56
 */
public interface DiscussyonghuyoujiDao extends BaseMapper<DiscussyonghuyoujiEntity> {
	
	List<DiscussyonghuyoujiVO> selectListVO(@Param("ew") Wrapper<DiscussyonghuyoujiEntity> wrapper);
	
	DiscussyonghuyoujiVO selectVO(@Param("ew") Wrapper<DiscussyonghuyoujiEntity> wrapper);
	
	List<DiscussyonghuyoujiView> selectListView(@Param("ew") Wrapper<DiscussyonghuyoujiEntity> wrapper);

	List<DiscussyonghuyoujiView> selectListView(Pagination page,@Param("ew") Wrapper<DiscussyonghuyoujiEntity> wrapper);
	
	DiscussyonghuyoujiView selectView(@Param("ew") Wrapper<DiscussyonghuyoujiEntity> wrapper);
	

}
